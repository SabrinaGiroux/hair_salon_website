from flask import jsonify, request, url_for
from flask_login import current_user
from psycopg2 import IntegrityError
from . import api_appointments
from models.database import db
from models.data_classes import Appointment

@api_appointments.route('/', methods=["GET"])
def get_all_appointments():
	'''returns a list of all appointments'''

	appointments = [Appointment(*appointment_db) for appointment_db in db.get_appointments()]
	if not appointments:
		return jsonify({"message": "No appointments found"}), 204

	appointments = [
		{
    		"id": appointment.id,
    		"status": appointment.status,
    		"approved": appointment.approved,
			"date": appointment.date,
    		"start_time": str(appointment.start_time),
    		"duration": appointment.duration,
			"venue": appointment.venue,
    		"client_id": appointment.client_id,
    		"staff_id": appointment.staff_id,
			"client_name": appointment.client_name,
    		"staff_name": appointment.staff_name,
    		"nbr_services": appointment.nbr_services,
    		"update_initiator_id": appointment.update_initiator_id,
    		"cancel_initiator_id": appointment.cancel_initiator_id
  		}
		for appointment in appointments
	]

	return jsonify(appointments),200