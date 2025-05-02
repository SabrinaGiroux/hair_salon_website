from flask import render_template
from . import admin
from models.database import db
from flask_login import login_required
from models.data_classes import User, Appointment, Service

@admin.route('/admin')
@login_required
def admin_panel():
    ''' renders the admin panel page '''

    ## Get data for clients, staff, admins, appointments and services
    clients = []
    staff = []
    admins = []
    appointments = []
    services = []

    for user_db in db.get_users("user_type = 'client'"):
        clients.append(User(*user_db))

    for user_db in db.get_users("user_type = 'staff'"):
        staff.append(User(*user_db))

    for user_db in db.get_users("user_type LIKE 'admin%'"):
        admins.append(User(*user_db))

    for appointment_db in db.get_appointments():
        appointments.append(appointment_db)

    for service_db in db.get_services():
        services.append(service_db)

    ## Arrange title, headers and data 
    tabs = [
    {
        "title": "clients",
        "headers": ["id", "username", "is_blocked", "is_signed_in", "warnings", "email", "profile_image"],
        "data": [
            {
                "id": user.id,
                "username": user.username,
                "is_blocked": user.is_blocked,
                "is_signed_in": user.is_signed_in,
                "warnings": user.warnings,
                "email": user.email,
                "profile_image": user.profile_image
            }
            for user in clients
        ]
    },
    {
        "title": "staff",
        "headers": ["id", "name", "username", "is_signed_in", "email", "phone_number", "address", "pay_rate", "specialty", "profile_image"],
        "data": [
            {
                "id": user.id,
                "name": user.name,
                "username": user.username,
                "is_signed_in": user.is_signed_in,
                "email": user.email,
                "phone_number": user.phone_number,
                "address": user.address,
                "pay_rate": user.pay_rate,
                "specialty": user.specialty,
                "profile_image": user.profile_image
            }
            for user in staff
        ]
    },
    {
        "title": "admins",
        "headers": ["id", "username", "is_signed_in", "admin_type", "access_level", "email", "phone_number", "name", "pay_rate", "profile_image"],
        "data": [
            {
                "id": user.id,
                "username": user.username,
                "is_signed_in": user.is_signed_in,
                "admin_type": user.user_type,
                "access_level": user.access_level,
                "email": user.email,
                "phone_number": user.phone_number,
                "name": user.name,
                "pay_rate": user.pay_rate,
                "profile_image": user.profile_image
            }
            for user in admins
        ]
    },
        {
            "title": "appointments",
            "headers": ["id", "date", "client", "professional"], 
            "data":appointments
        },
        {
            "title": "services",
            "headers": ["id", "name", "duration", "price", "materials"],
            "data":services
        }
    ]

    return render_template('admin_panel.html', tabs=tabs)

