from datetime import datetime, date, timedelta
import datetime
from math import ceil
from app import cache
import pdb
from flask import abort, redirect, render_template, flash, request, session, url_for
from flask_login import current_user, login_required
from . import appointment
from app.appointment.forms import NewAppointmentStaff, NewAppointmentClient, NewAppointmentAdmin, AppointmentForm, DeleteService, AddService, AppointmentFormOtherMember, DeleteAppointment
from models.data_classes import Appointment, Service, User
from models.database import Database
db = Database()


@appointment.route('/')
@cache.cached(timeout=300)
def appointments():
    ''' renders the appointments page '''
    appointments = []
    specialists = []

    for specialist_db in db.get_specialists():
        specialists.append(specialist_db[0])

    for appointment_db in db.get_appointments():
        appointments.append(Appointment(*appointment_db))
    
    is_signed_in = True if current_user.is_authenticated else False


    return render_template('appointments.html', appointments = appointments, specialists = specialists, is_signed_in=is_signed_in)

@appointment.route('/<int:user_id>')
@login_required
@cache.memoize(timeout=300)
def user_appointments(user_id):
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

    return render_template('appointments.html', appointments = appointments, specialists = specialists, is_signed_in = True, user_id=user_id)

@appointment.route('/appointment/<int:appointment_id>', methods=['GET', 'POST'])
@login_required
@cache.memoize(timeout=300)
def user_appointment(appointment_id):
    ''' renders the home page '''
    db_appointment = db.get_appointment(f'appointment_id = {appointment_id}')
    if db_appointment is None:
        flash('Appointment not found', 'danger')
        return redirect(url_for('appointment.appointments'))
    
    appointment = Appointment(*db_appointment)
    appointment_owners = db.get_appointmemt_owners(appointment)
    is_appointment_owner = True if current_user.id is appointment_owners[0][0] or current_user.id is appointment_owners[0][1] or current_user.user_type == 'admin_super' or current_user.user_type == 'admin_appoint' else False
    
    db_services = db.get_services(f'appointment_id = {appointment_id}')
    services = []
    for service_db in db_services:
        services.append(Service(*service_db))

    form = AppointmentForm(obj=appointment) if is_appointment_owner else AppointmentFormOtherMember(obj=appointment)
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

            ## Invalidate cache for appointments
            cache.delete_memoized(appointments)
            cache.delete_memoized(user_appointments, current_user.id)
            cache.delete_memoized(new_appointment)

            flash('Appointment updated successfully!', 'success')
        except Exception as e:
            flash(f'{e.__str__()}', 'danger')
            
        return redirect(url_for('appointment.user_appointment', appointment_id=appointment.id))
    
    return render_template('appointment.html', form=form, appointment=appointment, services=services, is_appointment_owner=is_appointment_owner)


@appointment.route('/new', methods=['GET', 'POST'])
@login_required
@cache.cached(timeout=300)
def new_appointment():
    ''' renders the home page '''
    user_type = current_user.user_type

    appointments = []
    db_user_appointments = db.get_appointments(f'client_id = {current_user.id} OR staff_id = {current_user.id}')

    if db_user_appointments:
        for appointment_db in db_user_appointments:
            appointments.append(Appointment(*appointment_db))
    else :
        flash('You have no existing appointments.', 'danger')

    specialists = []
    for specialist_db in db.get_specialists():
        specialists.append(specialist_db[0])

    form = NewAppointmentClient(specialists=specialists)
    if user_type == 'staff':
        form = NewAppointmentStaff()
    elif user_type == 'admin_appoint' or 'admin_super':
        form = NewAppointmentAdmin(specialists=specialists)
    
    if form.is_submitted():
        if not validate_new_appointment_form(form):
            return render_template('new_appointment.html', form=form, user_type=user_type, appointments=appointments)
        else:
            create_new_appointment(form)
            
            ## Invalidate cache for appointments
            cache.delete_memoized(appointments)
            cache.delete_memoized(user_appointments, current_user.id)
            cache.delete_memoized(new_appointment)

            flash('Appointment created successfully!', 'success')
            return redirect(url_for('appointment.user_appointments', user_id=current_user.id))
    
    return render_template('new_appointment.html', form=form, user_type=user_type, appointments=appointments)

@appointment.route("/appointment/<int:appointment_id>/service/delete/<int:service_id>", methods=['GET', 'POST'])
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

        ## Invalidate cache for appointments (since they show services)
        cache.delete_memoized(appointments)
        cache.delete_memoized(user_appointments, current_user.id)
        cache.delete_memoized(new_appointment)
        
        return redirect(url_for('appointment.user_appointment', appointment_id=service.appointment_id))

    return render_template('delete_service.html', appointment=appointment, service=service, form=form)

@appointment.route("/appointment/<int:appointment_id>/delete/", methods=['GET', 'POST'])
def delete_appointment(appointment_id):
    db_appointment = db.get_appointment(f'appointment_id = {appointment_id}')
    appointment = Appointment(*db_appointment)

    db_services = db.get_services(f'appointment_id = {appointment.id}')
    services = []
    for service_db in db_services:
        services.append(Service(*service_db))

    form = DeleteAppointment()
    if form.is_submitted():
        for service in services:
            delete_service(appointment.id, service.id)
        
        session.pop('_flashes', None)

        ## Invalidate cache for appointments
        cache.delete_memoized(appointments)
        cache.delete_memoized(user_appointments, current_user.id)
        cache.delete_memoized(new_appointment)

        db.delete_appointment(appointment)
        flash('Appointment deleted successfully!', 'success')
        return redirect(url_for('appointment.user_appointments', user_id = current_user.id))

    return render_template('delete_appointment.html', appointment=appointment, form=form)

@appointment.route("/appointment/<int:appointment_id>/service", methods=['GET', 'POST'])
def add_service(appointment_id):
    form = AddService()
    if form.validate_on_submit and form.services.data is not None:
        service_option = form.services.data
        service_name = form.services.label
        selected_service_name = ""
        for service_id, service_name in form.services.choices:
            if str(service_id) == service_option:
                selected_service_name = service_name
        
        new_service = createService(service_option, selected_service_name, appointment_id)
        db.add_service(new_service)
        refresh_db_appointment = db.get_appointment(f'appointment_id = {appointment_id}')
        refresh_appointment = Appointment(*refresh_db_appointment)

        (new_duration, new_nbr_services) = calculateAppointmentDurationAndServices(refresh_appointment)
        refresh_appointment.duration = new_duration
        refresh_appointment.nbr_services = new_nbr_services

        db.update_appointment(refresh_appointment)
        
        ## Invalidate cache for appointments
        cache.delete_memoized(appointments)
        cache.delete_memoized(user_appointments, current_user.id)
        cache.delete_memoized(new_appointment)

        return redirect(url_for('appointment.user_appointment', appointment_id=appointment_id))
    return render_template('add_service.html', form=form)

def createService(service_option, service_name, appointment_id):
    service_id = None
    appointment_id = appointment_id
    service_name = service_name
    service_duration = timedelta()
    service_price = 0
    match int(service_option):
        case 0: 
            service_duration = timedelta(minutes=45)
            service_price = 70
        case 1: 
            service_duration = timedelta(minutes=60)
            service_price = 90
        case 2: 
            service_duration = timedelta(minutes=75) 
            service_price = 100
        case 3: 
            service_duration = timedelta(minutes=45)
            service_price = 60
        case 4: 
            service_duration = timedelta(hours=3, minutes=30)
            service_price = 200
        case 5: 
            service_duration = timedelta(hours=2, minutes=30)
            service_price = 150
        case 6: 
            service_duration = timedelta(hours=3)
            service_price = 250
        case 7: 
            service_duration = timedelta(hours=2)
            service_price = 175
        case 8: 
            service_duration = timedelta(minutes=30)
            service_price = 40
        case 9: 
            service_duration = timedelta(minutes=20)
            service_price = 25
        case 10:
            service_duration = timedelta(minutes=45)
            service_price = 45
        case 11:
            service_duration = timedelta(minutes=60)
            service_price = 65
    
    service = Service(service_id, appointment_id, service_name, service_duration, service_price)
    return service
        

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

def validate_new_appointment_form(form):
    # validate that the date is in the future
    if not validate_new_appointment_date(form.date.data):
        flash('Cannot book an appointment for today or a past date.', 'error')
        return False
    
    # validate specialist is available
    if hasattr(form, 'specialists'):
        if form.specialists.data:
            if not validate_new_appointment_user_availability(form.specialists.data, form.date.data, form.time.data, True):
                flash('Sorry, the specialist you chose has an other appointment at that time.', 'error')
                return False
    
    # validate that client exists and is available
    if hasattr(form, 'client'):
        if not validate_new_appointment_client(form.client.data):
            flash('Sorry, the client you entered does not exist', 'error')
            return False
        
        if not validate_new_appointment_user_availability(form.client.data, form.date.data, form.time.data, False):
            flash('Sorry, the client you chose has an other appointment at that time.', 'error')
            return False

    
    # validate that current user is available
    if current_user.user_type == 'client':
        if not validate_new_appointment_user_availability(current_user.username, form.date.data, form.time.data, False):
            flash('Sorry, you already have an other appointment at that time.', 'error')
            return False
    
    if current_user.user_type == 'staff':
        if not validate_new_appointment_user_availability(current_user.name, form.date.data, form.time.data, True):
            flash('Sorry, you already have an other appointment at that time.', 'error')
            return False
    
    return True

def validate_new_appointment_date(selected_date):
    today = date.today()
    if selected_date <= today:
        return False
    return True

def validate_new_appointment_user_availability(selected_user, selected_date, selected_time, is_staff):
    appointments = []
    available = True
    if is_staff:
        db_appointments = db.get_specialist_appointment_by_name(selected_user)
    else:
        db_appointments = db.get_client_appointment_by_username(selected_user)

    for db_appointment in db_appointments:
        appointments.append(Appointment(*db_appointment))

    # Convert selected_time to a datetime object for easier comparison
    transformed_date = datetime.datetime(selected_date.year, selected_date.month, selected_date.day)
    transformed_time = datetime.timedelta(hours=int(selected_time))
    selected_datetime = transformed_date + transformed_time

    selected_end_datetime = selected_datetime

    for appointment in appointments:
        appointment_datetime = datetime.datetime.combine(appointment.date, appointment.start_time)

        # Calculate the end time of the existing appointment
        duration_hours, duration_minutes = 0, 0

        if 'h' in appointment.duration:
            duration_parts = appointment.duration.split('h')
            try:
                duration_hours = int(duration_parts[0].strip())
                if len(duration_parts) > 1:
                    minutes_part = duration_parts[1].lower().replace('min', '').strip()
                    duration_minutes = int(minutes_part) if minutes_part else 0
            except ValueError as e:
                flash(f"Error parsing duration (hours): {e}")
                return False
        elif 'min' in appointment.duration:
            minutes_part = appointment.duration.lower().replace('min', '').strip()
            try:
                duration_minutes = int(minutes_part)
            except ValueError as e:
                flash(f"Error parsing duration (minutes): {e}")
                return False
        else:
            try:
                duration_hours = int(appointment.duration.strip())
            except ValueError as e:
                flash(f"Error parsing duration (no 'h' or 'min'): {e}")
                return False
        appointment_end_datetime = appointment_datetime + datetime.timedelta(hours=duration_hours, minutes=duration_minutes)

        # Check for overlap:
        # 1. New appointment starts during existing appointment
        # 2. New appointment ends during existing appointment  (which is the same as starts in this case)
        # 3. Existing appointment is contained within the new appointment (which can be simplified)
        if (
            appointment_datetime < selected_datetime < appointment_end_datetime or
            selected_datetime <= appointment_datetime and selected_end_datetime >= appointment_end_datetime
        ):
            available = False
            break

    return available


def validate_new_appointment_client(client_username):
    client = db.get_user_by_username(client_username)
    if not client:
        return False
    else:
        return True


def create_new_appointment(form):
    # Convert form.date.data to a datetime object
    appointment_date = form.date.data
    appointment_datetime = datetime.datetime(
        appointment_date.year,
        appointment_date.month,
        appointment_date.day,
    )

    hour_value = int(form.time.data)
    start_time_timedelta = datetime.timedelta( hours = int(hour_value))

    appointment = Appointment(
        appointment_id = None, # will be assigned by db
        status = 'pending',
        approved = False,
        date = appointment_datetime,
        start_time = start_time_timedelta,
        duration = datetime.timedelta(minutes=0), # will be calulated when new services are added
        venue = None, # will be determined later
        client_id = None, # will be determined later
        staff_id = None, # will be determined later
        client_name = None, # will be determined later
        staff_name = None, # will be determined later
        nbr_services = 0,
        update_initiator_id = current_user.id,
        cancel_initiator_id = 'null'
    )

    if hasattr(form, 'specialists') and hasattr(form, 'client'):
        db_staff = db.get_user(f"name = '{form.specialists.data}'")
        staff = User(*db_staff)
    
        db_client = db.get_user(f"username = '{form.client.data}'")
        client = User(*db_client)

        appointment.staff_id = staff.id
        appointment.client_id = client.id

        appointment.staff_name = staff.name
        appointment.client_name = client.name

        appointment.venue = staff.venue
        

    # user creating appointment is client
    elif hasattr(form, 'specialists'):
        # get staff id from db
        db_staff = db.get_user(f"name = '{form.specialists.data}'")
        staff = User(*db_staff)

        appointment.staff_id = staff.id
        appointment.client_id = current_user.id

        appointment.staff_name = staff.name
        appointment.client_name = current_user.name

        appointment.venue = staff.venue
        
    # user creating appointment is specialist
    elif hasattr(form, 'client'):
        # get client from db
        db_client = db.get_user(f"username = '{form.client.data}'")
        client = User(*db_client)

        appointment.staff_id = current_user.id
        appointment.client_id = client.id

        appointment.staff_name = current_user.name
        appointment.client_name = client.name

        appointment.venue = current_user.venue
    
    try:
        db.add_appointment(appointment)
    except Exception as e:
        flash(e)
        
        