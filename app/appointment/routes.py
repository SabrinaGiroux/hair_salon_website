import pdb
from flask import abort, redirect, render_template, flash, url_for
from flask_login import current_user, login_required
from . import appointment
from app.appointment.forms import NewAppointment, AppointmentForm
from models.data_classes import Appointment, Service
from models.database import Database
db = Database()

@appointment.route('/')
def appointments():
    ''' renders the appointments page '''
    appointments = []
    specialists = []

    for specialist_db in db.get_specialists():
        specialists.append(specialist_db[0])

    for appointment_db in db.get_appointments():
        appointments.append(Appointment(*appointment_db))

    return render_template('appointments.html', appointments = appointments, specialists = specialists)

@appointment.route('/<int:user_id>')
@login_required
def user_appointments(user_id = None):
    ''' renders the appointments page for a specific user '''
    if current_user.id is not user_id:
        abort(403)
    
    appointments = []
    specialists = []

    for specialist_db in db.get_specialists():
        specialists.append(specialist_db[0])

    if user_id is not None:
        # get the appointments for the user
        db_user_appointments = db.get_appointments(f'client_id = {user_id} OR staff_id = {user_id}')

        if db_user_appointments:
            for appointment_db in db_user_appointments:
                appointments.append(Appointment(*appointment_db))
        else:
            flash('No appointments found for this user', 'danger')
    else:
        for appointment_db in db.get_appointments():
            appointments.append(Appointment(*appointment_db))

    return render_template('appointments.html', appointments = appointments, specialists = specialists)

@appointment.route('/appointment/<int:appointment_id>')
@login_required
def user_appointment(appointment_id):
    ''' renders the home page '''
    db_appointment = db.get_appointment(f'appointment_id = {appointment_id}')
    if db_appointment is None:
        flash('Appointment not found', 'danger')
        return redirect(url_for('appointment.appointments'))
    
    appointment = Appointment(*db_appointment)
    
    db_services = db.get_services(f'appointment_id = {appointment_id}')
    services = []
    for service_db in db_services:
        services.append(Service(*service_db))

    form = AppointmentForm(obj=appointment)
    return render_template('appointment.html', form=form, appointment=appointment, services=services)

@appointment.route('/new')
def new_appointment():
    ''' renders the home page '''
    form = NewAppointment()
    return render_template('new_appointment.html', form=form)