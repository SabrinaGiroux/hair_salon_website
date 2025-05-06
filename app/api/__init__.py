from flask import Blueprint

api = Blueprint('api', __name__, url_prefix="/api")

from .users import api_users

api.register_blueprint(api_users)