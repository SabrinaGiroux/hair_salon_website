from datetime import timedelta
import pdb
from flask import abort, redirect, render_template, flash, url_for
from flask_login import current_user, login_required
from . import appointment
from app.appointment.forms import NewAppointment, AppointmentForm, DeleteService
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

@appointment.route('/appointment/<int:appointment_id>', methods=['GET', 'POST'])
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
    if form.validate_on_submit():
        # Calculate the duration
        duration_timedelta = timedelta()
        for service in services:
            hours = 0
            minutes = 0
            just_hours = False
            just_minutes = False
            hours_and_minutes = False

            service_duration = service.service_duration.lower()
            if 'h' in service_duration and 'min' in service_duration:
                hours_and_minutes = True
            elif 'h' in service_duration:
                just_hours = True
            elif 'min' in service_duration:
                just_minutes = True

            if just_hours:
                parts = service_duration.split('h')
                hours = int(parts[0]) if parts else 0
                minutes = 0
            elif just_minutes:
                parts = service_duration.split('min')
                minutes = int(parts[0]) if parts else 0
                hours = 0
            elif hours_and_minutes:
                parts = service_duration.split('h')
                parts[1] = parts[1].replace('min', '')
                hours = int(parts[0]) if parts else 0
                minutes = int(parts[1]) if parts[1] else 0

            duration_timedelta += timedelta(hours=hours, minutes=minutes)
        
        updated_appointment = Appointment(
            appointment_id = appointment.id,
            status = appointment.status,
            approved = appointment.approved,
            date = form.date.data,
            start_time = form.start_time.data,
            duration = duration_timedelta,
            venue = appointment.venue,
            client_id = appointment.client_id,
            staff_id = appointment.staff_id,
            client_name = appointment.client_name,
            staff_name = appointment.staff_name,
            nbr_services = None,
            update_initiator_id = current_user.id,
            cancel_initiator_id = appointment.cancel_initiator_id
        )

            
        # Calculate the number of services
        updated_appointment.nbr_services = len(services)

        try:
            db.update_appointment(updated_appointment)
            flash('Appointment updated successfully!', 'success')
        except Exception as e:
            flash(f'{e.__str__()}', 'danger')
            
        return redirect(url_for('appointment.user_appointment', appointment_id=appointment.id))
    
    return render_template('appointment.html', form=form, appointment=appointment, services=services)

@appointment.route('/new')
def new_appointment():
    ''' renders the home page '''
    form = NewAppointment()
    return render_template('new_appointment.html', form=form)

@appointment.route("/appointment/<int:appointment_id>service/delete/<int:service_id>", methods=['GET', 'POST'])
def delete_service(appointment_id, service_id):
    db_service = db.get_service(f'service_id = {service_id}')
    service = Service(*db_service)
    db_appointment = db.get_appointment(f'appointment_id = {appointment_id}')
    appointment = Appointment(*db_appointment)

    form = DeleteService()
    if form.is_submitted():
        db.delete_service(service_id)
        refresh_db_appointment = db.get_appointment(f'appointment_id = {appointment_id}')
        refresh_appointment = Appointment(*refresh_db_appointment)

        (new_duration, new_nbr_services) = calculateAppointmentDurationAndServices(refresh_appointment)
        refresh_appointment.duration = new_duration
        refresh_appointment.nbr_services = new_nbr_services

        db.update_appointment(refresh_appointment)
        flash('Service deleted successfully!', 'success')
        return redirect(url_for('appointment.user_appointment', appointment_id=service.appointment_id))

    return render_template('delete_service.html', appointment=appointment, service=service, form=form)

def calculateAppointmentDurationAndServices(appointment):
        db_services = db.get_services(f'appointment_id = {appointment.id}')
        services = []
        for service_db in db_services:
            services.append(Service(*service_db))
        
        duration_timedelta = timedelta()
        for service in services:
            hours = 0
            minutes = 0
            just_hours = False
            just_minutes = False
            hours_and_minutes = False

            service_duration = service.service_duration.lower()
            if 'h' in service_duration and 'min' in service_duration:
                hours_and_minutes = True
            elif 'h' in service_duration:
                just_hours = True
            elif 'min' in service_duration:
                just_minutes = True

            if just_hours:
                parts = service_duration.split('h')
                hours = int(parts[0]) if parts else 0
                minutes = 0
            elif just_minutes:
                parts = service_duration.split('min')
                minutes = int(parts[0]) if parts else 0
                hours = 0
            elif hours_and_minutes:
                parts = service_duration.split('h')
                parts[1] = parts[1].replace('min', '')
                hours = int(parts[0]) if parts else 0
                minutes = int(parts[1]) if parts[1] else 0

            duration_timedelta += timedelta(hours=hours, minutes=minutes)

        # Calculate the number of services
        nbr_services = len(services)

        return (duration_timedelta, nbr_services)