from flask import Blueprint

appointment = Blueprint('appointment', __name__, template_folder='templates', static_folder='static')

from . import routes