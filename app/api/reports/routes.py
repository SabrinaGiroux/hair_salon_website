from flask import jsonify, request, url_for, render_template
from flask_jwt_extended import jwt_required
from . import api_reports
from models.database import db
from models.data_classes import Report
import datetime


### Commands to get JSON using curl
## GET: curl -X GET http://127.0.0.1:5008/api/reports 
## POST: curl http://127.0.0.1:5008/api/reports  -X "POST"  -d '{"rating":3, "feedback":"bad", "appointment_id": 1, "writer_id":1}' -H "Content-Type: application/json"

### Report API
@api_reports.route('/reports', methods=["GET"])
def reports():
    '''function that returns a list of all reports'''
    reports = [Report(*report_db) for report_db in db.get_reports()]

    if not reports:
        return jsonify({"error": "no reports exist"}), 404
    reports = [{"report_id": report.report_id, "appointment_id": report.appointment_id, "date": report.date, "feedback": report.feedback, "rating": report.rating, "writer_id": report.writer_id} for report in reports]

    return jsonify(reports),200


@api_reports.route('/reports/<int:id>', methods=["GET"])
def report(id):
    '''function that returns one report'''
    report = Report(*db.get_report(f"report_id = {id}"))

    if not report:
        return jsonify({"error": f"report with id {id} not found"}), 404
    report = {"report_id": report.report_id, "appointment_id": report.appointment_id, "date": report.date, "feedback": report.feedback, "rating": report.rating, "writer_id": report.writer_id}

    return jsonify(report),200

@api_reports.route('/reports/no-content', methods=["GET"])
def no_reports():
    ## similar to the one for users, displays what would happens if no reports were found
    return jsonify({"error": "no reports exist"}), 404

@api_reports.route('/reports', methods=["POST"])
@jwt_required
def create_report():
    '''function that creates a report'''
    data = request.json
    print(data)
    if "appointment_id" not in data or "writer_id" not in data:
        return jsonify({"error": "invalid data"}), 400
    
    ## Check if user and appointment exist
    if db.get_user(f"user_id = {data['writer_id']}") == None:
        return jsonify({"error": "user not found"}), 404
    
    if db.get_appointment(f"appointment_id = {data.get('appointment_id')}") == None:
        return jsonify({"error": "appointment not found"}), 404
    

    fields = f"appointment_id, date, feedback, rating, writer_id"
    values = f"{data.get("appointment_id")}, '{datetime.date.today()}', '{data.get("feedback")}', '{data.get("rating")}', {data.get("writer_id")}"
        
    print(values)
    
    report_added = db.add_report(fields, values)

    if (report_added):
        return jsonify({"message": f"Report added succesfully!"}), 201, {
            "Location": url_for("api.reports")
        }
    else:
        return jsonify({"error": "Failed to create report"}), 500

@api_reports.route('/reports/<int:id>', methods=["DELETE"], endpoint='delete_report')
@jwt_required
def delete_report(id):
    '''function that deletes a report'''
    report_db = db.get_report(f"report_id = {id}")

    if not report_db:
        return jsonify({"error": f"report with id {id} not found"}), 404
    
    report_deleted = db.delete_report(f'report_id = {id}')

    if (report_deleted):
        return jsonify({"message": f"Report deleted succesfully!", "id": id}), 204, {
            "Location": url_for("api.reports")
        }
    else:
        return jsonify({"error": "Failed to delete report"}), 500

    
@api_reports.route('/reports/<int:id>', methods=["PUT"], endpoint='edit_report')
# @jwt_required
def edit_report(id):
    '''function that edits a report'''
    report = db.get_report(f"report_id = {id}")
    if not report:
        return jsonify({"error": f"report with id {id} not found"}), 404
    
    data = request.get_json()
    
    fields_values = f"feedback='{data.get("feedback")}', rating={data.get("rating")}"

    updated = db.update_report(fields_values, f"report_id={id}")

    if (updated):
        return jsonify({"message": f"Report updated succesfully!", "id": id}), 201, {
            "Location": url_for("api.reports")
        }
    else:
        return jsonify({"error": "Failed to update report"}), 500

    




