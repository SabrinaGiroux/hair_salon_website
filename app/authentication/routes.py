from flask import render_template, flash, redirect, url_for, request
from . import authentication
from app.authentication.forms import RegisterForm, LoginForm, ProfileForm, ChangePasswordForm
from app.extensions import cache
from flask_login import login_user, logout_user, login_required, current_user
from models.data_classes import User
from models.database import Database
from utils import save_image
db = Database()
import os
import secrets
from PIL import Image
from flask import current_app
import magic

ALLOWED_IMAGE_TYPES = [
    'image/jpeg',
    'image/png',
    'image/gif',
    'image/heic',
    'image/heif',
    'image/svg+xml',
    'image/webp',
    'image/tiff'
]

import pdb


''' function that registers the routes for authentication '''
@authentication.route('/sign_in', methods=['GET', 'POST'])
def sign_in():
    ''' Renders the sign-in page and handles form submission '''
    form = LoginForm()
    if form.validate_on_submit():
        given_username = form.username.data
        given_password = form.password.data
        user_db = None
        try:
            user_db = db.get_user_by_username(given_username)

            if user_db is None:
                flash('Invalid credentials', 'error')
            else:
                user_obj = None
                try:
                    user_obj = User(*user_db)
                except Exception as e:
                    flash('Invalid credentials', 'error')
                if user_obj is None:
                    flash('Invalid credentials', 'error')
                elif not user_obj.check_password(given_password):
                    flash('Invalid crendentials', 'error')
                elif user_obj.is_blocked:
                    flash('You can no longer log in since you have been blocked', 'error')
                else:
                    login_user(user_obj)
                    cache.clear()
                    flash('Logged in successfully!', 'success')
                    return redirect(url_for('authentication.profile'))

            return render_template('sign_in.html', form=form)
        except Exception as e:
            flash('Connection to database failed, check connection to Dawson servers.', 'danger')

    return render_template('sign_in.html', form=form)

@authentication.route('/sign_up', methods=['GET', 'POST'])
def sign_up():
    ''' renders the home page '''
    form = RegisterForm()
    if form.validate_on_submit():
        # Check if the username already exists
        existing_user = db.get_user_by_username(form.username.data)
        if existing_user:
            flash('Username already exists. Please choose a different one.', 'error')
            return redirect(url_for('authentication.sign_up'))
        # Create a new user object
        user_type = 'staff' if form.is_staff.data else 'client'
        new_user = User(
            id = None,  # ID will be set by the database
            is_signed_in = 1,
            user_type = user_type,
            access_level = 0,
            username = form.username.data,
            email = form.email.data,
            name = None,
            profile_image = None,
            password = None, 
            phone_number = None,
            address = None,
            age = None
        )

        new_user.set_password(form.password.data)

        try:
            db.add_user(new_user)
        except Exception as e:
            flash('Error creating account. Please try again.', 'error')
            return redirect(url_for('authentication.sign_up'))
        
        flash('Account created successfully. Please sign in.', 'success')
        return redirect(url_for('authentication.sign_in'))
    return render_template('sign_up.html', form=form)

@authentication.route('/sign_out')
@login_required
def sign_out():
    cache.clear()
    logout_user()
    return redirect(url_for('authentication.sign_in'))

@authentication.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    ''' renders the home page '''
    form = ProfileForm( obj = current_user )

    is_staff = True if current_user.user_type == 'staff' else False
    is_admin = True if current_user.access_level > 0 else False

    if form.validate_on_submit():
        if form.profile_image.data:
            if isinstance(form.profile_image.data, str):
                # The data is the filename of the existing image, no new upload
                pass
            elif hasattr(form.profile_image.data, 'filename'): # Check if it's a FileStorage object
                if form.profile_image.data.filename != 'profile-placeholder.jpeg':
                    new_img_name = save_image(form.profile_image.data)

                    # sanitize image
                    new_img_name = save_image(form.profile_image.data)

                    if not new_img_name:
                        flash('This file cannot be used as a profile image')
                        # keep old profile picture
                        current_user.profile_image = current_user.profile_image
                    else:
                        current_user.profile_image = new_img_name
                else:
                    flash('Invalid file type. Only JPEG, PNG, GIF, HEIC, HEIF, SVG, WEBP, and TIFF images are allowed.', 'error')
            else:
                pass
        else:
            pass

        current_user.name = form.name.data
        current_user.email = form.email.data
        current_user.phone_number = form.phone_number.data
        current_user.address = form.address.data
        current_user.age = form.age.data
        current_user.specialty = form.specialty.data

        cache.delete("admin_view")
        db.update_user(current_user)
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('authentication.profile'))
    return render_template('profile.html', form=form, user=current_user, is_staff=is_staff, is_admin=is_admin)

@authentication.route('/password_change', methods=['GET', 'POST'])
@login_required
def password_change():
    ''' renders the change password page '''
    form = ChangePasswordForm()
    if form.validate_on_submit():
        current_user.set_password(form.new_password.data)
        db.update_user_password(current_user.id, current_user.password)
        flash(f'Password changed successfully! Please sign in again.', 'success')
        return redirect(url_for('authentication.sign_in'))
    return render_template('password_change.html', form=form, user=current_user)

def is_allowed_image(file_storage):
    '''Checks if the content of the provided file storage object has an allowed image MIME type.'''
    try:
        # mime stands for Multipurpose Internet Mail Extensions
        mime = magic.from_buffer(file_storage.read(2048), mime=True)
        file_storage.seek(0)
        return mime in ALLOWED_IMAGE_TYPES
    except Exception as e:
        flash(f"An error occurred while checking the file type: {e}", 'danger') 
        return False

# In app/authentication/routes.py
def save_image(form_file):
    '''
    Save an uploaded image file after verifying its type
    and sanitizing it by re-saving with Pillow.
    Generates a unique filename to prevent collisions.
    '''
    if form_file and is_allowed_image(form_file):
        random_hex = secrets.token_hex(8) # in case many users upload images with same original name
        root_name, f_ext = os.path.splitext(form_file.filename) # looks something like "my_image.jpeg"
        picture_fn = random_hex + f_ext.lower() # Ensure lowercase extension
        picture_path = os.path.join(current_app.root_path, 'static/images/profile', picture_fn)

        try:
            # added level of security / sanitation
            img = Image.open(form_file)
            img.save(picture_path) # Re-save to sanitize
            return picture_fn
        except Exception as e:
            flash(f'There was an error processing and saving image: {e}', 'error')
            return None
    return None
