from flask import jsonify, request, url_for
from flask_login import current_user
from . import api_users
from models.database import db
from models.data_classes import User

@api_users.route('/', methods="GET")
def get_all_users():
	''' returns a list of all users '''

	users = [User(user_db) for user_db in db.get_users()]
	if not users:
		return jsonify({"message": "No users found"}), 204
	users = [
		{
    		"user_id": user.user_id,
    		"is_active": user.is_signed_in,
    		"user_type": user.user_type,
			"access_level": user.access_level,
    		"username": user.username,
    		"email": user.email,
			"name": user.name,
    		"user_image": user.profile_image,
    		"phone_number": user.phone_number,
			"address": user.address,
    		"age": user.age,
    		"pay_rate": user.pay_rate,
    		"specialty": user.specialty,
    		"warnings": user.warnings,
    		"is_blocked": user.is_blocked
  		}
	for user in users]

	return jsonify(users),200

@api_users.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
	''' Returns a specific user based on their ID.'''
	user = User(*db.get_user_by_id(user_id))

	if not user:
		return jsonify({"message": "User not found"}), 404
	user = {
		"user_id": user.user_id,
		"is_active": user.is_signed_in,
		"user_type": user.user_type,
		"access_level": user.access_level,
		"username": user.username,
		"email": user.email,
		"name": user.name,
		"user_image": user.profile_image,
		"phone_number": user.phone_number,
		"address": user.address,
		"age": user.age,
		"pay_rate": user.pay_rate,
		"specialty": user.specialty,
		"warnings": user.warnings,
		"is_blocked": user.is_blocked
   }
	
	return jsonify(user), 200