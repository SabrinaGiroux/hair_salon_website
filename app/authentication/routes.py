from flask import render_template, flash, redirect, url_for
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
            flash('Invalid username of password')
        else:

            user_dict = {
                "user_id": user_db[0],
                "is_active": user_db[1],
                "user_type": user_db[2],
                "access_level": user_db[3],
                "username": user_db[4],
                "email": user_db[5],
                "name": user_db[6],
                "profile_image": user_db[7],
                "password": user_db[8],
                "phone_number": user_db[9],
                "address": user_db[10],
                "age": user_db[11],
                "pay_rate": user_db[12],
                "speciality": user_db[13]
            }
            user_obj = None
            try:
                user_obj = User(**user_dict)
            except Exception as e:
                flash('Invalid username of password')

            if user_obj is None:
                flash('Invalid username of password')
            elif given_password != user_obj.password:
                flash('Invalid username of password')
            else:
                return redirect(url_for('authentication.profile'))
            
    
    return render_template('sign_in.html', form=form)

@authentication.route('/sign_up')
def sign_up():
    ''' renders the home page '''
    form = RegisterForm()
    return render_template('sign_up.html', form=form)

@authentication.route('/profile')
def profile():
    ''' renders the home page '''
    form = ProfileForm()
    return render_template('profile.html', form=form)