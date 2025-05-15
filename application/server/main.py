# Ignore this file
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from flask_jwt_extended import JWTManager
from flask_cors import CORS
# import subpackages of our application
from . import config
from . import routes
from . import models

# Initialize extensions
db = SQLAlchemy()
jwt = JWTManager()


def create_app(config_name="default"):
    """Application factory function"""
    app = Flask(__name__)

    # Load configuration

    # Enable CORS
    # CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize extensions with app
    db.init_app(app)
    jwt.init_app(app)

    # Register blueprints
    # from server.routes import api_bp
    # app.register_blueprint(api_bp, url_prefix='/api')

    #JWT Code
        # load user
    @jwt.user_lookup_loader
    def user_lookup_callback(_jwt_headers, jwt_data):
        identity = jwt_data["sub"]

        return User.query.filter_by(username=identity).one_or_none()

    # additional claims

    @jwt.additional_claims_loader
    def make_additional_claims(identity):
        if identity == "janedoe123":
            return {"is_staff": True}
        return {"is_staff": False}

    # jwt error handlers

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_data):
        return jsonify({"message": "Token has expired", "error": "token_expired"}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return (
            jsonify(
                {"message": "Signature verification failed", "error": "invalid_token"}
            ),
            401,
        )

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return (
            jsonify(
                {
                    "message": "Request doesnt contain valid token",
                    "error": "authorization_header",
                }
            ),
            401,
        )
    
    @jwt.token_in_blocklist_loader
    def token_in_blocklist_callback(jwt_header,jwt_data):
        jti = jwt_data['jti']

        token = db.session.query(TokenBlocklist).filter(TokenBlocklist.jti == jti).scalar()

        return token is not None

    return app



def main():
    """
    Entry point for our program, sets up and configures the app
    and loads any ORM models for our database along with registering
    route functions for our API
    """

    main_app = Flask(__name__)

    cors = CORS(main_app, origins=[
        "http://localhost:5173", # Dev server
        "http://localhost:3000", # Production server (node server.js)
        "http://localhost:4173", # Production preview (npm run preview)
        "https://ralgazi.com"    # Live site url
    ])
    
    config.configure_app(main_app)

    models.setup_models(main_app)
    routes.setup_routes(main_app)

    main_app.run(debug=True)

if __name__ == '__main__':
    main()
