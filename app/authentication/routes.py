from flask import render_template, flash, redirect, url_for, request
from . import authentication
from app.authentication.forms import RegisterForm, LoginForm, ProfileForm
from flask_login import login_user, logout_user, login_required, current_user
from models.data_classes import User
from models.database import Database
db = Database()

import pdb


''' function that registers the routes for authentication '''
@authentication.route('/sign_in', methods=['GET', 'POST'])
def sign_in():
    ''' Renders the sign-in page and handles form submission '''
    form = LoginForm()
    if form.validate_on_submit():
        given_username = form.username.data
        given_password = form.password.data
        user_db = db.get_user_by_username(given_username)

        if user_db is None:
            flash('Invalid user_db is None')
        user_obj = None
        try:
            user_obj = User(user_db[0], user_db[1], user_db[2], user_db[3], user_db[4], user_db[5], user_db[6], user_db[7], user_db[8], user_db[9], user_db[10], user_db[11], user_db[12], user_db[13])
        except Exception as e:
            flash('Invalid trying to create user_obj')
        if user_obj is None:
            flash('Invalid user_obj is None')
        elif given_password != user_obj.password:
            flash('Invalid password incorrect')
        else:
            login_user(user_obj)
            return redirect(url_for('authentication.profile'))
            
    
    return render_template('sign_in.html', form=form)

@authentication.route('/sign_up')
def sign_up():
    ''' renders the home page '''
    form = RegisterForm()
    return render_template('sign_up.html', form=form)

@authentication.route('/profile', methods=['GET', 'POST'])
def profile():
    ''' renders the home page '''
    form = ProfileForm( obj = current_user )

    if form.validate_on_submit():
        current_user.email = form.email.data
        current_user.phone_number = form.phone_number.data
        current_user.address = form.address.data
        current_user.age = form.age.data
        current_user.speciality = form.speciality.data

        db.update_user(current_user)
        flash('Profile updated successfully.')
        return redirect(url_for('authentication.profile'))
    return render_template('profile.html', form=form, user=current_user)
