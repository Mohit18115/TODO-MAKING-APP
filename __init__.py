from flask import Flask, jsonify
from flask_cors import CORS  # Add this line
from app.config import config
from app.extensions import db, migrate
import os

def create_app(config_name=None):
    """Application factory function"""
    
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    # Create Flask app instance
    app = Flask(__name__)
    
    # Enable CORS for all routes (ADD THIS LINE)
    CORS(app)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # ... rest of your code remains the same
    
    # Initialize extensions with app
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Import models to ensure they're known to Flask-Migrate
    from app.models import user, task
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.tasks import tasks_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    
    # Health check route
    @app.route('/health')
    def health_check():
        return jsonify({
            'status': 'healthy',
            'message': 'TaskFlow API is running'
        })
    
    return app