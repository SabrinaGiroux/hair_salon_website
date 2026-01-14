from flask import Blueprint

report = Blueprint('report', __name__, template_folder='templates', static_folder='static', url_prefix='/reports')

from . import routes