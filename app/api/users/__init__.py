from flask import Blueprint

api_users = Blueprint('api_users', __name__, url_prefix="/api/users")

from . import routes