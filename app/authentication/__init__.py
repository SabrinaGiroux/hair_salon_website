from flask import Blueprint

authentication = Blueprint('authentication', __name__, template_folder='templates', static_folder='static', url_prefix='/authentication')

from . import routes