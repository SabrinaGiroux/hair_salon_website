from flask import render_template,  login_required
from forms import ReportForm
from . import report


''' function that registers the routes for report '''
@report.route('/reports')
@login_required
def reports():
    ''' renders a list of all reports '''
    ## Add authentication to make sure they are allowed to see all reports
    reports = db.get_records("reports") 

    return render_template('reports.html', reports=reports)

@report.route('/<int:user_id>/reports')
def user_reports(user_id):
    ''' renders a list of reports a user is involved in '''

    user_reports = db.get_records("reports", "user_id = user_id")

    return render_template('reports.html', reports=user_reports)


@report.route('/report')
def user_report(report_id):
    ''' renders the individual report page '''

    report = db.get_record("reports", "report_id = report_id")

    return render_template('report.html', report=report)

@report.route('/new_report')
def user_report():
    ''' renders the page to create a new report'''
    report_form = ReportForm

    if report_form.validate_on_submit():
        ## Create new report

        ## Add it to the database

        ## redirect to list of user reports
        pass

    return render_template('report.html', )

