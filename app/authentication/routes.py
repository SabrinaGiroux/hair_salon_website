from flask import render_template
from . import authentication
from app.authentication.forms import RegisterForm, LoginForm, ProfileForm


''' function that registers the routes for authentication '''
@authentication.route('/sign_in')
def sign_in():
    ''' renders the home page '''
    form = LoginForm()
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