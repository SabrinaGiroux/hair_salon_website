from flask import render_template
from . import main


''' function that registers the routes for main '''
@main.route('/')
@main.route('/home')
def home():
    ''' renders the home page '''
    return render_template('home.html')


@main.route('/about')
def about():
    ''' renders the about page '''
    return render_template('about.html')
