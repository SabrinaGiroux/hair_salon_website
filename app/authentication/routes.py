from flask import render_template
from . import authentication


''' function that registers the routes for authentication '''
@authentication.route('/sign_in')
def sign_in():
    ''' renders the home page '''
    return render_template('sign_in.html')

@authentication.route('/sign_up')
def sign_up():
    ''' renders the home page '''
    return render_template('sign_up.html')

@authentication.route('/profile')
def profile():
    ''' renders the home page '''
    return render_template('profile.html')