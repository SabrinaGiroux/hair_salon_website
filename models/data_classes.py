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

