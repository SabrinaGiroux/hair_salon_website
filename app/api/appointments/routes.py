from flask import jsonify, request, url_for
from flask_jwt_extended import jwt_required
from psycopg2 import IntegrityError
from . import api_appointments
from models.database import db
from models.data_classes import Appointment, Service
from app.appointment.routes import delete_service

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


@api_appointments.route('/no_content', methods=["GET"])
def no_content():
    ''' 
        this route is only for display purposes
        it imitates what would happen if get_all_appointments(): was called
        and there were no appointments in the database
    '''
    return jsonify({"message": "No appointments found"}), 204


@api_appointments.route('/<int:appointment_id>', methods=['GET'])
def get_appointment_by_id(appointment_id):
	''' Returns a specific appointment based on its ID.'''
	db_appointment = db.get_appointment(f"appointment_id = '{appointment_id}'")
     
	if not db_appointment:
		return jsonify({"message": "Appointmnt not found"}), 404
    
	appointment_obj = Appointment(*db_appointment)

	appointment = {
		    "id": appointment_obj.id,
    		"status": appointment_obj.status,
    		"approved": appointment_obj.approved,
			"date": appointment_obj.date,
    		"start_time": str(appointment_obj.start_time),
    		"duration": appointment_obj.duration,
			"venue": appointment_obj.venue,
    		"client_id": appointment_obj.client_id,
    		"staff_id": appointment_obj.staff_id,
			"client_name": appointment_obj.client_name,
    		"staff_name": appointment_obj.staff_name,
    		"nbr_services": appointment_obj.nbr_services,
    		"update_initiator_id": appointment_obj.update_initiator_id,
    		"cancel_initiator_id": appointment_obj.cancel_initiator_id
	}
	
	return jsonify(appointment), 200

@api_appointments.route('/<int:appointment_id>', methods=['PUT'])
@jwt_required
def modify_appointment(appointment_id):
	'''Modifies an existing appointment'''

	db_appointment = db.get_appointment(f"appointment_id = '{appointment_id}'")
     
	if not db_appointment:
		return jsonify({"message": "Appointment not found"}), 404
	
	appointment_obj = Appointment(*db_appointment)

	data = request.get_json()
	if not data:
		return jsonify({"message": "No data sent"}), 400
	
	# Check if any fields are provided for modification
	updated = False
    # Update account details
	if 'status' in data:
		appointment_obj.status = data['status']
		updated = True
	if 'approved' in data:
		appointment_obj.approved = data['approved']
		updated = True
	if 'date' in data:
		appointment_obj.date = data['date']
		updated = True
	if 'start_time' in data:
		appointment_obj.start_time = str(data['start_time'])
		updated = True
	if 'duration' in data:
		appointment_obj.duration = data['duration']
		updated = True
	if 'venue' in data:
		appointment_obj.venue = data['venue']
		updated = True
	if 'nbr_services' in data:
		appointment_obj.nbr_services = (data['nbr_services'])
		updated = True
	if 'update_initiator_id' in data:
		appointment_obj.update_initiator_id = (data['update_initiator_id'])
		updated = True
	if 'cancel_initiator_id' in data:
		appointment_obj.cancel_initiator_id = (data['cancel_initiator_id'])
		updated = True
	
	appointment = {
		    "id": appointment_obj.id,
    		"status": appointment_obj.status,
    		"approved": appointment_obj.approved,
			"date": appointment_obj.date,
    		"start_time": str(appointment_obj.start_time),
    		"duration": appointment_obj.duration,
			"venue": appointment_obj.venue,
    		"client_id": appointment_obj.client_id,
    		"staff_id": appointment_obj.staff_id,
			"client_name": appointment_obj.client_name,
    		"staff_name": appointment_obj.staff_name,
    		"nbr_services": appointment_obj.nbr_services,
    		"update_initiator_id": appointment_obj.update_initiator_id,
    		"cancel_initiator_id": appointment_obj.cancel_initiator_id
	}

	if not updated:
		return jsonify({"message": "Given field(s) cannot be modified"}), 400
	
	try:
		db.update_appointment(appointment_obj)
		return jsonify(appointment), 200
	except Exception as e:
		return jsonify({"message": "Could not update appointment", "error": str(e)}), 500
	
@api_appointments.route('/<int:appointment_id>', methods=['DELETE'], endpoint='delete_appointment')
@jwt_required
def delete_appointment(appointment_id):
	'''Deletes a specific appointment based on its ID.'''
	db_appointment = db.get_appointment(f"appointment_id = '{appointment_id}'")
     
	if not db_appointment:
		return jsonify({"message": "Appointment not found"}), 404
	else:
		try:
			appointment = Appointment(*db_appointment)
			#  get all services in appointment
			db_services = db.get_services(f"appointment_id = '{appointment.id}'")
			services = []
			for service_db in db_services:
				services.append(Service(*service_db))

				# delete all services before deleting appointment
				for service in services:
					delete_service(appointment.id, service.id)

			# delete appointment once it has no more services
			db.delete_appointment(Appointment(*db_appointment))
			return jsonify({"message": "Appointment successfully deleted"}), 200
		except Exception as e:
			return jsonify({"message": "Could not delete appointment", "error": str(e)}), 500