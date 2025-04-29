from flask import jsonify, request, url_for
from flask_login import current_user
from . import api
from models.database import db
from models.data_classes import Report, User, Appointment
import datetime




### Report API
@api.route('/reports', methods="GET")
def reports():
    '''function that returns a list of all reports'''
    reports = [Report(report_db) for report_db in db.get_reports()]

    if not reports:
        return jsonify({"error": "no reports exist"}), 404
    reports = [{"report_id": report[0], "appointment_id": report[1], "date": report[2], "feedback": report[3], "rating": report[4], "writer_id": report[5]} for report in reports]

    return jsonify(reports),200


@api.route('/reports/<int:id>', methods="GET")
def report(id):
    '''function that returns one report'''
    report = Report(**db.get_report(f"report_id = {id}"))

    if not report:
        return jsonify({"error": f"report with id {id} not found"}), 404
    report = {"report_id": report[0], "appointment_id": report[1], "date": report[2], "feedback": report[3], "rating": report[4], "writer_id": report[5]}

    return jsonify(report),200


@api.route('/reports', methods="POST")
def create_report(id):
    '''function that creates a report'''
    data = request.json
    if "appointment_id" not in data:
        return jsonify({"error": "invalid data"}), 400
    
    data['writer_id'] = current_user.user_id
    fields = f"appointment_id, date, feedback, rating, writer_id"
    values = f"{data.get("appointment_id")}, '{datetime.date.today()}', '{data.get("feedback")}', '{data.get("rating")}', {data.get("writer_id")}"
        
    report_added = db.add_report(fields, values)

    if (report_added):
        return jsonify({"message": f"Report added succesfully!", "id": id}), 201, {
            "Location": url_for("api.reports")
        }
    else:
        return jsonify({"error", "Failed to create report"}), 500

@api.route('/reports/<int:id>', methods=["DELETE"])
def delete_report(id):
    '''function that deletes a report'''
    report = Report(**db.get_report(f"report_id = {id}"))

    if not report:
        return jsonify({"error": f"report with id {id} not found"}), 404
    
    report_deleted = db.delete_report(id)

    if (report_deleted):
        return jsonify({"message": f"Report deleted succesfully!", "id": id}), 204, {
            "Location": url_for("api.reports")
        }
    else:
        return jsonify({"error", "Failed to delete report"}), 500

    
@api.routes('/reports/<int:id>', methods=["PUT"])
def edit_report(id):
    '''function that edits a report'''
    report = Report(**db.get_report(f"report_id = {id}"))
    if not report:
        return jsonify({"error": f"report with id {id} not found"}), 404
    
    data = request.get_json()
    
    fields_values = f"feedback='{data.get("feedback")}', rating='{data.get("rating")}'"

    updated = db.update_report(fields_values, f"report_id={id}")

    if (updated):
        return jsonify({"message": f"Report updated succesfully!", "id": id}), 204, {
            "Location": url_for("api.reports")
        }
    else:
        return jsonify({"error", "Failed to update report"}), 500

    









