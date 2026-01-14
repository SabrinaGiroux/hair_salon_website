import datetime
from flask import jsonify, render_template, request
from flask_jwt_extended import create_access_token
from flask_login import current_user
from datetime import datetime, date, timedelta

from models.data_classes import User
from . import api
from models.database import Database
db = Database()

@api.route("/", methods=["GET", "POST"])
def api_root():
	return render_template('api.html', user=current_user)

@api.route("/api-login", methods=["POST"])  
def api_login():
    ''' Handles API login and returns a JWT '''
    data = request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"message": "Missing username or password"}), 400

    username = data.get('username')
    password = data.get('password')

    user_db = db.get_user_by_username(username)
    if not user_db:
        return jsonify({"message": "Invalid credentials"}), 401

    user_obj = User(*user_db)
    if not user_obj.check_password(password):
        return jsonify({"message": "Invalid credentials"}), 401

    if user_obj.is_blocked:
        return jsonify({"message": "Account is blocked"}), 403

    access_token = create_access_token(
        identity=user_obj.id,
        additional_claims={"username": user_obj.username},
        expires_delta=datetime.timedelta(minutes=30)
    )
    return jsonify({
        	"access_token": access_token,
            "user": {
                "id": user_obj.id,
                "username": user_obj.username
			}
		}
    ), 200