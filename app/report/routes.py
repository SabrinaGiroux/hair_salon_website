from flask import render_template, redirect, url_for, flash, abort, request
from flask_login import current_user, login_required
from models.data_classes import Report, Appointment, User
from models.database import db
from app.report.forms import NewReport, ReportForm
from . import report
import datetime

@report.route('/')
@login_required
def reports():
    ''' renders a list of all reports '''
    reports=[]

    reports_db = db.get_reports() 
    for report in reports_db:
        reports.append(Report(*report))

    return render_template('reports.html', reports=reports)



@report.route('/user<int:user_id>')
@login_required
def user_reports(user_id):
    ''' renders a list of reports a user is involved in '''
    reports=[]

    user_reports_db = db.get_reports(f"writer_id = {user_id}")
    for report in user_reports_db:
        reports.append(Report(*report))

    return render_template('reports.html', reports=reports)


@report.route('/<int:appointment_id>/feedback')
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
        reports.append(Report(**report))

    # Get both client and hairdresser report seperately
    client_report = None
    staff_report = None

    for report in reports:
        if (report.writer_id == current_appointment.staff_id):
            staff_report = report
        else:
            client_report = report


    return render_template('appointment_reports.html', client=client_report, staff=staff_report)

@report.route('/new_report', methods=["GET","POST"])
@login_required
def new_report():
    ''' renders the page to create a new report'''
    report_form = NewReport()

    appointments = []
    appointments_db = db.get_appointments(f"client_id = {current_user.id} or staff_id = {current_user.id}")

    if (appointments_db is not None):
        for app in appointments_db: 
            appointments.append(Appointment(*app))

    if report_form.validate_on_submit():
        ## Create new report
        fields = f"appointment_id, date, feedback, rating, writer_id"
        values = f"{report_form.appointment_id.data}, '{datetime.date.today()}', '{report_form.feedback.data}', '{report_form.rating.data}', 1"
        
        ## Add it to the database
        added = db.add_report(fields, values)
        if (added):
            flash("Your feedback has been submitted")

            ## redirect to list of user reports
            return redirect(url_for("report.user_reports", user_id='1'))
        else:
            flash("There was a server error and your report was not submitted")

    return render_template('new_report.html', form=report_form, appointments=appointments)



@report.route("/<int:report_id>", methods=["GET","POST"])
@login_required
def report_details(report_id):
    ''' shows the details of a report given the report id'''
    
    report_db = db.get_report(f"report_id = {report_id}") 
    
    if report_db is None:
        abort(404, description="Report not found")
    
    report = Report(*report_db)
    writer = User(*db.get_report_writer(report.report_id))

    report_form = ReportForm(feedback=report.feedback, rating=report.rating)

    if report_form.validate_on_submit():
        # update the report
        report.rating = report_form.rating.data
        report.feedback = report_form.feedback.data

        success = db.update_report(f"rating='{report.rating}', feedback='{report.feedback}'", f"report_id={report_id}")

        if (success):
            flash("Report updated succesfully!")
        else:
            flash("There was an error updating your report")


    return render_template('report.html', report=report, form=report_form, writer=writer)


@report.route("/delete/<int:report_id>", methods=["GET","POST"])
@login_required
def delete_report(report_id):
    ''' shows a page to delete your report'''
    report_db = db.get_report(f"report_id = {report_id}")

    if report_db is None:
        abort(404, "could not find report")

    report = Report(*report_db)

    if request.method == 'POST':
        deleted = db.delete_report(f'report_id = {report_id}')
        if (deleted):
            flash("Report deleted succesfully")
            return redirect(url_for('report.user_reports', user_id=current_user.id))
        else:
            flash("There was an error deleting your report")

    return render_template('delete_report.html', report=report)