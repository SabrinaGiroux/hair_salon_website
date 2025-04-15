from flask import render_template
from . import appointment


''' function that registers the routes for appointment '''
@appointment.route('/appointments')
def appointments():
    ''' renders the home page '''
    return render_template('appointments.html')

@appointment.route('/appointment')
def user_appointment():
    ''' renders the home page '''
    return render_template('appointment.html')

@appointment.route('/new_appointment')
def new_appointment():
    ''' renders the home page '''
    return render_template('new_appointment.html')