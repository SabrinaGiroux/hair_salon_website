from flask import Flask
from config import Config
from app.main import routes as main_routes
from app.appointment import routes as appointment_routes
from app.authentication import routes as auth_routes
from app.report import routes as report_routes
from app.administration import routes as admin_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    # Register the blueprints
    app.register_blueprint(main_routes.main)
    app.register_blueprint(appointment_routes.appointment)
    app.register_blueprint(auth_routes.authentication)
    app.register_blueprint(report_routes.report)
    app.register_blueprint(admin_routes.admin)
    return app