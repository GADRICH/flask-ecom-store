"""
Application factory module.
Creates and configures the Flask application instance.
"""

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import config

# Initialize extensions (will be configured in create_app)
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()

# Configure login settings
login_manager.login_view = 'auth.login'  # Redirect to login page when authentication is required
login_manager.login_message = 'Please log in to access this page.'

def create_app(config_name='default'):
    """
    Application factory function.
    Creates and configures the Flask app instance.
    
    Args:
        config_name: Configuration to use ('development', 'production', 'testing', 'default')
    
    Returns:
        Configured Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions with the app
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Register blueprints (modular components of the application)
    from app.auth import auth_bp
    from app.admin import admin_bp
    from app.products import products_bp
    from app.cart import cart_bp
    from app.orders import orders_bp
    
    # Register each blueprint with its URL prefix
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(products_bp, url_prefix='/products')
    app.register_blueprint(cart_bp, url_prefix='/cart')
    app.register_blueprint(orders_bp, url_prefix='/orders')
    
    # Main routes (homepage)
    @app.route('/')
    def index():
        """Homepage route"""
        return render_template('index.html')
    
    return app

# User loader function for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    """Load a user from the database by their ID"""
    from app.models import User
    return User.query.get(int(user_id))