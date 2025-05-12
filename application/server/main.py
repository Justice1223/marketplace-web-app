# Ignore this file
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect

# import subpackages of our application
from . import config
from . import routes
from . import models

# Initialize extensions
db = SQLAlchemy()


def create_app(config_name="default"):
    """Application factory function"""
    app = Flask(__name__)

    # Load configuration

    # Enable CORS
    # CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize extensions with app
    db.init_app(app)

    # Register blueprints
    # from server.routes import api_bp
    # app.register_blueprint(api_bp, url_prefix='/api')

    return app


def main():
    """
    Entry point for our program, sets up and configures the app
    and loads any ORM models for our database along with registering
    route functions for our API
    """

    main_app = Flask(__name__)
    
    config.configure_app(main_app)

    models.setup_models(main_app)
    routes.setup_routes(main_app)

    main_app.run(debug=True)

if __name__ == '__main__':
    main()
