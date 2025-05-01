# ------------------- Report class -----------------
class Report:
    ''' Class representing a report'''
    def __init__(self, **kwargs):
        self.report_id = kwargs.get("report_id")
        self.appointment_id = kwargs.get("appointment_id")
        self.date = kwargs.get("date")
        self.feedback = kwargs.get("feedback")
        self.rating = kwargs.get("rating")
        self.writer_id = kwargs.get("writer_id")

# ------------------- Appointment class -----------------

class Appointment:
    ''' Class representing a appointment'''
    def __init__(self, **kwargs):
        self.appointment_id = kwargs.get("appointment_id")
        self.status = kwargs.get("status")
        self.approved = kwargs.get("approved")
        self.date = kwargs.get("date")
        self.start_time = kwargs.get("start_time")
        self.end_time = kwargs.get("end_time")
        self.venue = kwargs.get("venue")
        self.client_id = kwargs.get("client_id")
        self.staff_id = kwargs.get("staff_id")
        self.client_name = kwargs.get("client_name")
        self.staff_name = kwargs.get("staff_name")
        self.nbr_services = kwargs.get("nbr_services")
        self.update_initiator_id = kwargs.get("update_initiator_id")
        self.cancel_initiator_id = kwargs.get("cancel_initiator_id")

# ------------------- User class -----------------
class User:
    ''' Class representing a user'''
    ''' By default, all users are members'''
    
    def __init__(self, **kwargs):
        self.user_id = kwargs.get("user_id")
        self.is_active = kwargs.get("is_active")
        self.user_type = kwargs.get("user_type", 'member')
        self.access_level = kwargs.get("access_level", 1)
        self.username = kwargs.get("username")
        self.email = kwargs.get("email")
        self.name = kwargs.get("name")
        self.profile_image = kwargs.get("profile_image")
        self.password = kwargs.get("password")
        self.phone_number = kwargs.get("phone_number")
        self.address = kwargs.get("address")
        self.age = kwargs.get("age")
        self.pay_rate = kwargs.get("pay_rate", None)
        self.speciality = kwargs.get("speciality", None)
        self.is_blocked = kwargs.get("is_blocked")
        self.warnings = kwargs.get("warnings")

class AdminUser (User):
    ''' Class representing an admin user'''
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_type = 'admin_user'
        self.access_level = 2
        
class AdminAppoint (User):
    ''' Class representing an admin appoint'''
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_type = 'admin_appoint'
        self.access_level = 3

class AdminSuper (User):
    ''' Class representing an admin super'''
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_type = 'admin_super'
        self.access_level = 3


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
