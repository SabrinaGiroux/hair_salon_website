from flask import render_template, redirect, url_for, flash, abort, request
from . import admin
from models.database import db
from flask_login import login_required, current_user
from app.authentication.forms import ProfileForm
from app.administration.forms import CreateUserForm
from models.data_classes import User, Appointment, Service

@admin.route('/admin')
@login_required
def admin_panel():
    ''' renders the admin panel page '''
    if current_user.user_type not in ('admin_super', 'admin_user','admin_appoint'):
        abort(403)

    ## Get data for clients, staff, admins, appointments and services
    clients = []
    staff = []
    admins = []
    appointments = []
    services = []

    for user_db in db.get_users("user_type = 'client' ORDER BY user_id"):
        clients.append(User(*user_db))

    for user_db in db.get_users("user_type = 'staff'  ORDER BY user_id"):
        staff.append(User(*user_db))

    for user_db in db.get_users("user_type LIKE 'admin%'  ORDER BY user_id"):
        admins.append(User(*user_db))

    for appointment_db in db.get_appointments():
        appointments.append(Appointment(*appointment_db))

    for service_db in db.get_services():
        services.append(service_db)

    ## Arrange title, headers and data 
    tabs = [
    {
        "title": "clients",
        "headers": ["user_id", "username", "name", "is_blocked", "is_signed_in", "warnings", "email", "profile_image", "actions"],
        "data": [
            {
                "user_id": user.id,
                "username": user.username,
                "is_blocked": user.is_blocked,
                "warnings": user.warnings,
                "name": user.name,
                "is_signed_in": user.is_signed_in,
                "email": user.email,
                "age": user.age,
                "phone_number": user.phone_number,
                "address": user.address,
                "profile_image": user.profile_image
            }
            for user in clients
        ]
    },
    {
        "title": "staff",
        "headers": ["user_id", "name", "username", "is_signed_in", "email", "phone_number", "address", "pay_rate", "specialty", "profile_image", "deletion"],
        "data": [
            {
                "user_id": user.id,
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
        "headers": ["user_id", "username", "is_signed_in", "admin_type", "access_level", "email", "phone_number", "name", "pay_rate", "profile_image", "deletion"],
        "data": [
            {
                "user_id": user.id,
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
            "headers": ["id", "date", "status", "approved", "client", "professional", "actions"], 
            "data": [
                {
                    "id": app.appointment_id,
                    'date': app.date,
                    "status": app.status,
                    "approved": app.approved,
                    "client": f'{app.client_name} ({app.client_id})',
                    "professional": f'{app.staff_name} ({app.staff_id})'
                }
                
            for app in appointments]
        },
        {
            "title": "services",
            "headers": ["id", "appointment_id", "name", "duration", "price"],
            "data":services
        }
    ]

    return render_template('admin_panel.html', tabs=tabs)

@admin.route('/admin/warn-user/<int:id>', methods=["POST"])
@login_required
def warn_user(id):
    if current_user.user_type not in ('admin_super', 'admin_user'):
        abort(403)

    user = User(*db.get_user_by_id(id))

    ## If the user's warnings are at three, reset it and block them
    if user.warnings == 3:
        user.warnings = 0
        user.is_blocked = True
    else:
        user.warnings = user.warnings + 1

    updatedUser = db.update_user(user)
    if (updatedUser):
        ## Add a message to say it was successful
        flash(f"User {id} was succesfully warned!")
        db.add_log(f"'{current_user.id}', 'warned user {id}'")
    else:
        flash(f"Error: {id}'s warnings were not updated ")

    return redirect(url_for('admin.admin_panel'))


@admin.route('/admin/activate-user/<int:id>', methods=["POST"])
@login_required
def activate_user(id):
    if current_user.user_type not in ('admin_super', 'admin_user'):
        abort(403)

    user = User(*db.get_user_by_id(id))
    user.is_blocked = False

    updatedUser = db.update_user(user)
    if (updatedUser):
        ## Add a message to say it was successful
        db.add_log(f"'{current_user.id}', 'activated user {id}'")
        flash(f"User {id}'s account was succesfully activated!")
    else:
        flash(f"Error: {id}'s account was not activated")

    return redirect(url_for('admin.admin_panel'))



@admin.route('/admin/deactivate-user/<int:id>', methods=["POST"])
@login_required
def deactivate_user(id):
    if current_user.user_type not in ('admin_super', 'admin_user'):
        abort(403)

    user = User(*db.get_user_by_id(id))
    user.is_blocked = True

    updatedUser = db.update_user(user)
    if (updatedUser):
        ## Add a message to say it was successful
        db.add_log(f"'{current_user.id}', 'blocked user {id}'")
        flash(f"User {id}'s account was succesfully blocked!")
    else:
        flash(f"Error: {id} was not blocked")

    return redirect(url_for('admin.admin_panel'))

@admin.route('/admin/create-user', methods=["POST", "GET"])
@login_required
def create_user():
    if current_user.user_type not in ('admin_super', 'admin_user'):
        abort(403)

    form = CreateUserForm()

    if form.validate_on_submit():
        # The below code is mostly copied from authentication.sign_up
        # Check if the username already exists
        existing_user = db.get_user_by_username(form.username.data)
        if existing_user:
            flash('Username already exists. Please choose a different one.', 'error')
            return redirect(url_for('admin.create_user'))
        # Create a new user object
        user_type = form.user_type.data
        new_user = User(
            id = None,  # ID will be set by the database
            is_signed_in = 1,
            user_type = user_type,
            access_level = 0,
            username = form.username.data,
            email = form.email.data,
            name = None,
            profile_image = None,
            password = None, 
            phone_number = None,
            address = None,
            age = None
        )

        new_user.set_password(form.password.data)

        try:
            db.add_user(new_user)
        except Exception as e:
            flash('Error creating account. Please try again.', 'error')
            return redirect(url_for('authentication.sign_up'))
        
        flash('Account created successfully. ', 'success')
        db.add_log(f"'{current_user.id}', 'create user {new_user.name}'")
        return redirect(url_for('admin.admin_panel'))


    return render_template("new_user.html", form=form)

@admin.route("/admin/profile/<int:id>",  methods=["POST", "GET"])
@login_required
def profile(id):
    if current_user.user_type not in ('admin_super', 'admin_user'):
        abort(403)

    user_db = db.get_user_by_id(id)

    if (user_db is None):
        abort(404)
        
    user = User(*user_db)

    form = ProfileForm(obj=user)

    return render_template("profile.html", form=form)


@admin.route('/admin/delete-user/<int:id>', methods=["POST", "GET"])
@login_required
def delete_user(id):
    if current_user.user_type not in ('admin_super', 'admin_user'):
        abort(403)

    user = User(*db.get_user_by_id(id))

    if request.method == "POST":
        deleted = db.delete_user(user.id)

        if (deleted):
            ## Add a message to say it was successful
            flash(f"User {id}'s account was succesfully deleted!")
            db.add_log(f"'{current_user.id}', 'deleted user {id}'")
            return redirect(url_for('admin.admin_panel'))
        else:
            flash(f"Error: User {id}'s account was not deleted")

    return render_template('delete_user.html', user=user)



@admin.route('/admin/admin_log', methods=["POST", "GET"])
@login_required
def admin_log():
    if current_user.user_type != 'admin_super':
        abort(403)

    logs = db.get_logs()
    
    return render_template('admin_log.html', logs=logs)
