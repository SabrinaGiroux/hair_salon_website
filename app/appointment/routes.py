import pdb
from flask import render_template, flash
from . import appointment
from app.appointment.forms import NewAppointment, AppointmentForm
from models.data_classes import Appointment
from models.database import Database
db = Database()


''' function that registers the routes for appointment '''
@appointment.route('/')
def appointments():
    ''' renders the home page '''
    appointments = []

    for appointment_db in db.get_appointments():
        appointments.append(Appointment(*appointment_db))

    return render_template('appointments.html', appointments = appointments)

@appointment.route('/<int:appointment_id>')
def user_appointment():
    ''' renders the home page '''
    form = AppointmentForm()
    return render_template('appointment.html', form=form)

@appointment.route('/new')
def new_appointment():
    ''' renders the home page '''
    form = NewAppointment()
    return render_template('new_appointment.html', form=form)