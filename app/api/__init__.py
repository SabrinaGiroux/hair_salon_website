from flask import Blueprint

api = Blueprint('api', __name__, url_prefix="/api")

from .users import api_users
from .reports import api_reports
from .appointments import api_appointments

api.register_blueprint(api_users)
api.register_blueprint(api_reports)
api.register_blueprint(api_appointments)