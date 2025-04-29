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
            flash('Invalid username or password 0')
        user_obj = None
        try:
            user_obj = User(user_db[0], user_db[1], user_db[2], user_db[3], user_db[4], user_db[5], user_db[6], user_db[7], user_db[8], user_db[9], user_db[10], user_db[11], user_db[12], user_db[13])
        except Exception as e:
            flash('Invalid username or password 1')
        if user_obj is None:
            flash('Invalid username or password 2')
        elif given_password != user_obj.password:
            flash('Invalid username or password 3')
        else:
            login_user(user_obj)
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
    form = ProfileForm(obj = current_user)
    return render_template('profile.html', form=form)