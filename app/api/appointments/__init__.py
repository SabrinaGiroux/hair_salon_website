from flask import Blueprint

api_appointments = Blueprint('api_appointments', __name__, url_prefix="/appointments")

from . import routes