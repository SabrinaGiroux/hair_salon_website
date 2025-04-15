from flask import render_template
from . import appointment


''' function that registers the routes for appointment '''
@appointment.route('/appointments')
def appointments():
    ''' renders the home page '''
    return render_template('appointments.html')