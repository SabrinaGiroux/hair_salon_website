from flask import render_template
from . import appointment
from app.appointment.forms import NewAppointment, Appointment


''' function that registers the routes for appointment '''
@appointment.route('/appointments')
def appointments():
    ''' renders the home page '''
    return render_template('appointments.html')

@appointment.route('/appointment')
def user_appointment():
    ''' renders the home page '''
    form = Appointment()
    return render_template('appointment.html', form=form)

@appointment.route('/new_appointment')
def new_appointment():
    ''' renders the home page '''
    form = NewAppointment()
    return render_template('new_appointment.html', form=form)