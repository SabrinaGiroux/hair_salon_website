from flask import Flask, render_template
from config import Config
from flask_login import LoginManager
from app.extensions import cache
from models.data_classes import User
from app.main import routes as main_routes
from app.appointment import routes as appointment_routes
from app.authentication import routes as auth_routes
from app.report import routes as report_routes
from app.administration import routes as admin_routes
from app.api import api
from flask_jwt_extended import JWTManager

from models.database import Database
db_instance = Database()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # handle login manager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'authentication.sign_in'
    cache.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.get_user_by_id(int(user_id))
    
    # handle jwt manager
    app.config['JWT_SECRET_KEY'] = Config.JWT_SECRET_KEY
    app.config['JWT_ACCESS_TOKEN_EXPIRY'] = Config.JWT_ACCESS_TOKEN_EXPIRY
    jwt_manager = JWTManager()
    jwt_manager.init_app(app)

    # handle errors
    @app.errorhandler(403)
    def forbidden_page(error):
        print("Custom 403 handler called from factory!")
        return render_template('403.html'), 403

    # Register the blueprints
    app.register_blueprint(main_routes.main)
    app.register_blueprint(appointment_routes.appointment)
    app.register_blueprint(auth_routes.authentication)
    app.register_blueprint(report_routes.report)
    app.register_blueprint(admin_routes.admin)
    app.register_blueprint(api) # Register the main api blueprint, subroutes are registered in app/api/__init__.py
    return app