from flask import Blueprint

api_reports = Blueprint('api', __name__, url_prefix="/api")

from . import routes
