from flask import Blueprint

api_reports = Blueprint('api_reports', __name__)

from . import routes
