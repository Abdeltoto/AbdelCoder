import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import config

db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_name='default'):
    """Application factory"""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config[config_name])
    
    # Ensure instance folder exists
    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass
    
    # Ensure upload and output folders exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'admin.login'
    login_manager.login_message = 'Veuillez vous connecter pour accéder à cette page.'
    
    # Register blueprints
    from app.admin import bp as admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    from app.public import bp as public_bp
    app.register_blueprint(public_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
        # Create default admin user if not exists
        from app.models import User
        if not User.query.filter_by(username=app.config['ADMIN_USER']).first():
            user = User(username=app.config['ADMIN_USER'])
            user.set_password(app.config['ADMIN_PASS'])
            db.session.add(user)
            db.session.commit()
    
    return app

