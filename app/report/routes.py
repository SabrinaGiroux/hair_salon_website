from flask import render_template, redirect, url_for, flash
from flask_login import current_user, login_required
from models.data_classes import Report, Appointment
from models.database import db
from app.report.forms import NewReport, ReportForm
from . import report
import datetime


''' function that registers the routes for report '''
@report.route('/reports')
def reports():
    ''' renders a list of all reports '''
    reports=[]

    reports_db = db.get_reports() 
    for report in reports_db:
        reports.append(Report(**{"report_id":report[0], "appointment_id":report[1], "date":report[2], "feedback":report[3], "rating":report[4], "writer_id":report[5]}))

    return render_template('reports.html', reports=reports)



@report.route('/<int:user_id>/reports')
def user_reports(user_id):
    ''' renders a list of reports a user is involved in '''
    reports=[]

    user_reports_db = db.get_reports(f"writer_id = {user_id}")
    for report in user_reports_db:
        reports.append(Report(**{"report_id":report[0], "appointment_id":report[1], "date":report[2], "feedback":report[3], "rating":report[4], "writer_id":report[5]}))

    return render_template('reports.html', reports=reports)


@report.route('/<int:appointment_id>/report-summary')
def report_summary(appointment_id):
    ''' renders the individual report page with both the hairdresser and client report'''
    reports=[]

    appointment_db = db.get_appointment(f"appointment_id = {appointment_id}")
    current_appointment = Appointment(**{"appointment_id":appointment_db[0],"status":appointment_db[1], "approved":appointment_db[2],
                                       "date":appointment_db[3], "start_time":appointment_db[4], "end_time":appointment_db[5], "venue":appointment_db[6],
                                       "client_id": appointment_db[7], "staff_id":appointment_db[8], "client_name":appointment_db[9], "staff_name":appointment_db[10], 
                                       "nbr_services": appointment_db[11], "update_initiator_id":appointment_db[12], "cancel_initiator_id":appointment_db[13]})



    # Get a list includes both the client and hairdresser feedback
    reports_db = db.get_reports(f"appointment_id = {appointment_id}") 
    for report in reports_db:
        reports.append(Report(**{"report_id":report[0], "appointment_id":report[1], "date":report[2], "feedback":report[3], "rating":report[4], "writer_id":report[5]}))

    # Get both client and hairdresser report seperately
    client_report = None
    staff_report = None

    for report in reports:
        if (report.writer_id == current_appointment.staff_id):
            staff_report = report
        else:
            client_report = report


    return render_template('report_summary.html', client=client_report, staff=staff_report)

@report.route('/<int:appointment_id>/new_report', methods=["GET","POST"])
def new_report(appointment_id):
    ''' renders the page to create a new report'''
    report_form = NewReport()

    appointment_db = db.get_appointment(f"appointment_id = {appointment_id}")
    current_appointment = Appointment(**{"appointment_id":appointment_db[0],"status":appointment_db[1], "approved":appointment_db[2],
                                       "date":appointment_db[3], "start_time":appointment_db[4], "end_time":appointment_db[5], "venue":appointment_db[6],
                                       "client_id": appointment_db[7], "staff_id":appointment_db[8], "client_name":appointment_db[9], "staff_name":appointment_db[10], 
                                       "nbr_services": appointment_db[11], "update_initiator_id":appointment_db[12], "cancel_initiator_id":appointment_db[13]})



    if report_form.validate_on_submit():
        ## Create new report
        fields = f"appointment_id, date, feedback, rating, writer_id"
        values = f"{appointment_id}, '{datetime.date.today()}', '{report_form.feedback.data}', '{report_form.rating.data}', 1"
        
        ## Add it to the database
        db.add_report(fields, values)
        flash("Your feedback has been submitted")

        ## redirect to list of user reports
        return redirect(url_for("report.user_reports", user_id='1'))

    return render_template('new_report.html', form=report_form, appointment=current_appointment)

@report.route("/<int:report_id>/report-details")
def report_details(report_id):
    ''' shows the details of a report given the report id'''
    
    report_db = db.get_report(f"report_id = {report_id}") 
    report = Report(**{"report_id":report_db[0], "appointment_id":report_db[1], "date":report_db[2], "feedback":report_db[3], "rating":report_db[4], "writer_id":report_db[5]})

    report_form = ReportForm(feedback=report.feedback, rating=report.rating)

    return render_template('report_details.html', report=report, form=report_form)