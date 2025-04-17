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

