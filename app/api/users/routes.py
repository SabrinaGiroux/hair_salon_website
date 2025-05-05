from flask import jsonify, request, url_for
from flask_login import current_user
from psycopg2 import IntegrityError
from . import api_users
from models.database import db
from models.data_classes import User

@api_users.route('/', methods=["GET"])
def get_all_users():
	''' returns a list of all users '''

	users = [User(*user_db) for user_db in db.get_users()]
	if not users:
		return jsonify({"message": "No users found"}), 204
	users = [
		{
    		"id": user.id,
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
	db_user = db.get_user_by_id(user_id)
     
	if not db_user:
		return jsonify({"message": "User not found"}), 404
    
	user = User(*db_user)

	user = {
		"id": user.id,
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

@api_users.route('/<int:user_id>', methods=['PUT'])
def modify_user(user_id):
    '''Modifies an existing user's account details and/or access level.'''
    db_user = db.get_user_by_id(user_id)
    if not db_user:
        return jsonify({"message": "User not found"}), 404
    
    user = User(*db_user)

    data = request.get_json()
    if not data:
        return jsonify({"message": "No data sent"}), 400

	# Check if any fields are provided for modification
    updated = False
    # Update account details
    if 'name' in data:
        user.name = data['name']
        updated = True
    if 'email' in data:
        user.email = data['email']
        updated = True
    if 'phone_number' in data:
        user.phone_number = data['phone_number']
        updated = True
    if 'address' in data:
        user.address = data['address']
        updated = True
    if 'age' in data:
        user.age = data['age']
        updated = True
    if 'specialty' in data:
        user.specialty = data['specialty']
        updated = True
    if 'password' in data:
        user.set_password(data['password'])
        updated = True

    # Update access levels
    if 'warnings' in data:
        user.warnings = data['warnings']
        updated = True
    if 'is_blocked' in data:
        user.is_blocked = data['is_blocked']
        updated = True

    if not updated:
        return jsonify({"message": "Given field(s) cannot be modified"}), 400

    try:
        db.update_user(user)
        return jsonify(user.__dict__()), 200
    except Exception as e:
        return jsonify({"message": "Could not update user", "error": str(e)}), 500

@api_users.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    '''Deletes a specific user based on their ID.'''
    user = db.get_user_by_id(user_id)
    if not user:
        return jsonify({"message": "User not found"}), 404
    else:
        try:
              db.delete_user(user_id)
              return jsonify({"message": "Account successfully deleted"}), 200
        except Exception as e:
             return jsonify({"message": "Could not delete user", "error": str(e)}), 500

@api_users.route('/', methods=['POST'])
def create_user():
    '''Creates a new user'''
    data = request.get_json()
    if not data:
        return jsonify({"message": "Invalid request body"}), 400

    required_fields = ['user_type', 'access_level', 'username', 'email', 'password']
    if not all(field in data for field in required_fields):
        return jsonify({"message": "Missing required fields"}), 400

    new_user = User(
        username = data['username'],
        email = data['email'],
        password = None,
        name = None,
        phone_number = None,
        address = None,
        age = None,
        user_type = data['user_type'],
        access_level = None,
        is_active = 1,
        user_image = None,
        specialty = None,
        warnings = 0,
        is_blocked = False
    )
    
    new_user.set_password(data['password'])
    
    if new_user.user_type == 'client':
       new_user.access_level = 0
    elif new_user.user_type == 'staff':
        new_user.access_level = 1
    elif new_user.user_type == 'admin_user':
        new_user.access_level = 2
    elif new_user.user_type == 'admin_appoint':
        new_user.access_level = 3
    elif new_user.user_type == 'admin_super':
        new_user.access_level = 4 
    
    try:
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"user_id": new_user.id}), 201
    except IntegrityError as e:
        db.session.rollback()
        return jsonify({"message": "User could not be created", "error": "Username or email already exists"}), 409
    except Exception as e:
        return jsonify({"message": "Could not create user", "error": str(e)}), 500
