# Ignore this file

from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate

# Initialize extensions
db = SQLAlchemy()
# migrate = Migrate()

def create_app(config_name="default"):
    """Application factory function"""
    app = Flask(__name__)
    
    # Load configuration
    from application.server.config import config_by_name
    app.config.from_object(config_by_name[config_name])
    
    # Enable CORS
    # CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Initialize extensions with app
    db.init_app(app)
    # migrate.init_app(app, db)
    
    # Register blueprints
    from app.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    @app.route('/health')
    def health_check():
        return {"status": "healthy"}
    
    return app