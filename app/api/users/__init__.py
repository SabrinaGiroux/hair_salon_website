from flask import Blueprint

api_users = Blueprint('api_users', __name__, url_prefix="/users")

from . import routes