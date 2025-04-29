from flask import render_template
from . import admin

''' function that registers the routes for appointment '''
@admin.route('/admin')
def appointments():
    ''' renders the admin panel page '''

    # !!Todo: Get data for clients, staff, admins, appointments 
    tabs = [
        {"title": "clients", "headers": ["id", "name", "status", "phone number", "address", "user image"], "data":[("9928", "eliza", "1", "000-000-0000", "321 Av de Montreal", "default_user.png"), ("2321", "matthew", "1", "000-000-0000", "101 Av de Montreal", "default_user.png")]},
        {"title": "staff", "headers": ["id", "name", "pay rate", "phone number", "user image"],  "data":[("1", "sarah", "22.5", "000-000-0000", "default_user.png"), ("2", "mike", "18", "000-000-0000","default_user.png")]},
        {"title": "admins", "headers": ["id", "name", "access", "phone number", "user image"], "data":[("023", "melania", 4,  "000-000-0000", "default_user.png"), ("021", "sabrina", 4,  "000-000-0000", "default_user.png")]},
        {"title": "appointments", "headers": ["id", "date", "client", "professional"],  "data":[("1", "2025-04-30", "eliza", "sarah"),("2","2025-05-02", "eliza","mike")]},
        {"title": "services", "headers": ["id", "name", "duration", "price", "materials"],  "data":[("1", "haircut and styling", "30", "30", "scissors, hair products"),("1", "manicure", "30", "20", "nail polish")]}
    ]

    return render_template('admin_panel.html', tabs=tabs)

