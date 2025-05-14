from flask import render_template, redirect, url_for, flash, abort, request
from flask_login import current_user, login_required
from models.data_classes import Report, Appointment, User
from models.database import db
from app.extensions import cache
from app.report.forms import NewReport, ReportForm
from . import report
import datetime

@report.route('/')
@login_required
@cache.cached(timeout=300, key_prefix="reports_view")
def reports():
    ''' renders a list of all reports '''
    ## authenticate user
    if current_user.user_type not in ("admin_super", "admin_appoint"):
        abort(403)

    reports=[]

    reports_db = db.get_reports() 
    for report in reports_db:
        reports.append(Report(*report))

    return render_template('reports.html', reports=reports)



@report.route('/user<int:user_id>')
@login_required
@cache.memoize(timeout=300)
def user_reports(user_id):
    ''' renders a list of reports a user is involved in '''
    reports=[]
    
    ## authenticate user
    if current_user.id is not user_id:
        abort(403)

    ## get reports with this user id
    user_reports_db = db.get_reports(f"writer_id = {user_id}")
    for report in user_reports_db:
        reports.append(Report(*report))

    return render_template('reports.html', reports=reports)


@report.route('/<int:appointment_id>/summary')
@login_required
@cache.memoize(timeout=300)
def report_summary(appointment_id):
    ''' renders the individual report page with both the hairdresser and client report'''
    
    reports=[]
    appointment_db = db.get_appointment(f"appointment_id = {appointment_id}")

    if appointment_db is None:
        abort(404)

    current_appointment = Appointment(*appointment_db)
    
    ## authenticate user
    if current_user.user_type not in ("admin_appoint", "admin_super"):
        abort(403)


    # Get a list includes both the client and hairdresser feedback
    reports_db = db.get_reports(f"appointment_id = {appointment_id}") 
    for report in reports_db:
        reports.append(Report(*report))

    # Get both client and hairdresser report seperately
    client_report = None
    staff_report = None

    for report in reports:
        if (report.writer_id == current_appointment.staff_id):
            staff_report = report
        else:
            client_report = report


    return render_template('appointment_reports.html', app=current_appointment, client=client_report, staff=staff_report)

@report.route('/new_report', methods=["GET","POST"])
@login_required
def new_report():
    ''' renders the page to create a new report'''
    report_form = NewReport()

    ## get a list of appointments
    appointments = []
    appointments_db = db.get_appointments_without_report(f"(a.client_id = {current_user.id} or a.staff_id = {current_user.id})")

    if (appointments_db is not None):
        for app in appointments_db: 
            appointments.append(Appointment(*app))


    if report_form.validate_on_submit():
        ## Create new report
        fields = f"appointment_id, date, feedback, rating, writer_id"
        values = f"{report_form.appointment_id.data}, '{datetime.date.today()}', '{report_form.feedback.data}', '{report_form.rating.data}', {current_user.id}"
        
        ## Add it to the database
        added = db.add_report(fields, values)
        if (added):
            ## Invalidate cache for reports
            cache.delete("admin_view")
            cache.delete("report_view")
            cache.delete_memoized(user_reports, current_user.id)
            cache.delete_memoized(report_summary, report_form.appointment_id.data)

            flash("Your feedback has been submitted", "success")

            ## redirect to list of user reports
            return redirect(url_for("report.user_reports", user_id=f'{current_user.id}'))
        else:
            flash("There was a server error and your report was not submitted", "error")

    return render_template('new_report.html', form=report_form, appointments=appointments)



@report.route("/<int:report_id>", methods=["GET","POST"])
@login_required
@cache.memoize(timeout=300)
def report_details(report_id):
    ''' shows the details of a report given the report id'''

    
    report_db = db.get_report(f"report_id = {report_id}") 
    
    if report_db is None:
        abort(404)
    
    report = Report(*report_db)
    writer = User(*db.get_report_writer(report.report_id))

    ## authenticate user
    if current_user.user_type not in ("admin_super", "admin_appoint") and current_user.id is not writer.id :
        abort(403)


    report_form = ReportForm(feedback=report.feedback, rating=report.rating)

    if report_form.validate_on_submit():
        # update the report
        report.rating = report_form.rating.data
        report.feedback = report_form.feedback.data

        success = db.update_report(f"rating='{report.rating}', feedback='{report.feedback}'", f"report_id={report_id}")

        if (success):

            ## Invalidate cache for this report and summary
            cache.delete("admin_view")
            cache.delete_memoized(report_details, report_id)
            cache.delete_memoized(report_summary, report.appointment_id)
            
            flash("Report updated succesfully!", "success")
        else:
            flash("There was an error updating your report", "error")


    return render_template('report.html', report=report, form=report_form, writer=writer)


@report.route("/delete/<int:report_id>", methods=["GET","POST"])
@login_required
def delete_report(report_id):
    ''' shows a page to delete your report'''
    report_db = db.get_report(f"report_id = {report_id}")

    if report_db is None:
        abort(404)

    user_report = Report(*report_db)

    ## authenticate user
    if current_user.user_type not in ("admin_super", "admin_appoint") and current_user.id is not user_report.writer_id:
        abort(403)

    if request.method == 'POST':
        deleted = db.delete_report(f'report_id = {report_id}')
        if (deleted):
            ## Invalidate cache for reports
            cache.delete("admin_view")
            cache.delete("report_view")
            cache.delete_memoized(report_details, report_id)
            cache.delete_memoized(user_reports, current_user.id)
            cache.delete_memoized(report_summary, user_report.appointment_id)

            flash("Report deleted succesfully", "success")
            return redirect(url_for('report.user_reports', user_id=current_user.id))
        else:
            flash("There was an error deleting your report", "error")

    return render_template('delete_report.html', report=user_report)