from flask import render_template
from . import admin

''' function that registers the routes for appointment '''
@admin.route('/admin')
def appointments():
    ''' renders the admin panel page '''

    # !!Todo: Get data for clients, staff, admins, appointments 
    tabs = [
        {"title": "clients", "headers": ["id", "name"], "data":[("9928", "eliza"), ("2321", "matthew")]},
        {"title": "staff", "headers": ["id", "name" ],  "data":[("012", "sarah"), ("304", "mike")]},
        {"title": "admins", "headers": ["id", "name" ], "data":[("023", "melania"), ("021", "sabrina")]},
        {"title": "appointments", "headers": ["date", "client", "professional"],  "data":[("2025-04-30", "eliza", "sarah"), ("2025-05-02", "eliza","mike")]}
    ]

    return render_template('admin_panel.html', tabs=tabs)

