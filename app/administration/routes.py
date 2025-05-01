from flask import render_template
from . import admin
from models.database import db
from models.data_classes import User, Appointment, Service

''' function that registers the routes for appointment '''
@admin.route('/admin')
def admin_panel():
    ''' renders the admin panel page '''

    ## Get data for clients, staff, admins, appointments and services
    clients = []
    staff = []
    admins = []
    appointments = []
    services = []

    for user_db in db.get_users("user_type = 'client'"):
        clients.append(user_db)

    for user_db in db.get_users("user_type = 'staff'"):
        staff.append(user_db)

    for user_db in db.get_users("user_type LIKE 'admin%'"):
        admins.append(user_db)

    for appointment_db in db.get_appointments():
        appointments.append(appointment_db)

    for service_db in db.get_services():
        services.append(service_db)

    tabs = [
        {"title": "clients", "headers": ["id", "is_active", "user_type", "access_level", "username", "email", "name", "profile_image", "password", "phone_number", "address", "age", "pay_rate", "specialty", "is_blocked","warnings"], "data":clients},
        {"title": "staff", "headers": ["id", "is_active", "user_type", "access_level", "username", "email", "name", "profile_image", "password", "phone_number", "address", "age", "pay_rate", "specialty", "is_blocked","warnings"],  "data":staff},
        {"title": "admins", "headers": ["id", "is_active", "user_type", "access_level", "username", "email", "name", "profile_image", "password", "phone_number", "address", "age", "pay_rate", "specialty", "is_blocked","warnings"], "data":admins},
        {"title": "appointments", "headers": ["id", "date", "client", "professional"],  "data":appointments},
        {"title": "services", "headers": ["id", "name", "duration", "price", "materials"],  "data":services}
    ]

    return render_template('admin_panel.html', tabs=tabs)

