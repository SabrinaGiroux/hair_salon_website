from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from models.database import Database
db = Database()

# ------------------- Report class -----------------
class Report:
    ''' Class representing a report'''
    def __init__(self, report_id, appointment_id, date, feedback, rating, writer_id):
        self.report_id = report_id
        self.appointment_id = appointment_id
        self.date = date
        self.feedback = feedback
        self.rating = rating
        self.writer_id = writer_id
# ------------------- Appointment class -----------------

class Appointment:
    ''' Class representing a appointment'''
    def __init__(self, appointment_id, status, approved, date, start_time, end_time, venue, client_id, staff_id, client_name, staff_name, nbr_services, update_initiator_id, cancel_initiator_id):
        self.appointment_id = appointment_id
        self.status = status
        self.approved = approved
        self.date = date
        self.start_time = start_time
        self.end_time = end_time
        self.venue = venue
        self.client_id = client_id
        self.staff_id = staff_id
        self.client_name = client_name
        self.staff_name = staff_name
        self.nbr_services = nbr_services
        self.update_initiator_id = update_initiator_id
        self.cancel_initiator_id = cancel_initiator_id

# ------------------- User class -----------------
class User (UserMixin):
    ''' Class representing a user'''
    ''' By default, all users are members'''
    
    def __init__(self, id, is_signed_in, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age, pay_rate = None, specialty = None, warnings = 0, is_blocked = False, venue = ''):
        self.id = id
        self.is_signed_in = is_signed_in
        self.user_type = user_type
        self.access_level = access_level
        self.username = username
        self.email = email
        self.name = name
        self.profile_image = profile_image
        self.password = password
        self.phone_number = phone_number
        self.address = address
        self.age = age
        self.pay_rate = pay_rate
        self.specialty = specialty
        self.warnings = warnings
        self.is_blocked = is_blocked
        self.venue = venue

    def get_id(self):
        return self.id
    
    def is_active(self): 
        return True
    
    def get_user_by_id(given_user_id):
        user_db = db.get_user_by_id(given_user_id)
        if user_db:
            return User(*user_db)
        return None 
    
    def set_password(self, new_password):
        self.password = generate_password_hash(new_password)

    def check_password(self, given_password):
        return check_password_hash(self.password, given_password)
    
    def __dict__(self):
        return {
            "id": self.id,
            "is_signed_in": self.is_signed_in,
            "user_type": self.user_type,
            "access_level": self.access_level,
            "username": self.username,
            "email": self.email,
            "name": self.name,
            "profile_image": self.profile_image,
            "phone_number": self.phone_number,
            "address": self.address,
            "age": self.age,
            "pay_rate": self.pay_rate,
            "specialty": self.specialty,
            "warnings": self.warnings,
            "is_blocked": self.is_blocked
        }

class AdminUser (User):
    ''' Class representing an admin user'''
    def __init__(self, user_id, is_active, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age):
        super().__init__(user_id, is_active, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age)
        self.user_type = 'admin_user'
        self.access_level = 2
        
class AdminAppoint (User):
    ''' Class representing an admin appoint'''
    def __init__(self, user_id, is_active, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age):
        super().__init__(user_id, is_active, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age)
        self.user_type = 'admin_appoint'
        self.access_level = 3

class AdminSuper (User):
    ''' Class representing an admin super'''
    def __init__(self, user_id, is_active, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age):
        super().__init__(self, user_id, is_active, user_type, access_level, username, email, name, profile_image, password, phone_number, address, age)
        self.user_type = 'admin_super'
        self.access_level = 4


# ------------------- Service class -----------------
class Service:
    ''' Class representing a service'''
    def __init__(self, **kwargs):
        self.service_id = kwargs.get("service_id")
        self.appointment_id = kwargs.get("appointment_id")
        self.service_name = kwargs.get("service_name")
        self.service_duration = kwargs.get("service_duration")
        self.service_price = kwargs.get("service_price")
        self.service_materials = kwargs.get("service_materials")
