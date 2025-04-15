from flask import render_template
from . import report


''' function that registers the routes for report '''
@report.route('/reports')
def reports():
    ''' renders the home page '''
    return render_template('reports.html')

@report.route('/report')
def user_report():
    ''' renders the home page '''
    return render_template('report.html')
