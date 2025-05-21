# Ignore this file
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from flask_jwt_extended import JWTManager, unset_jwt_cookies
from flask_cors import CORS
# import subpackages of our application
from . import config
from . import routes
from . import models

from .extensions import db, jwt, cors

from .models import User, TokenBlocklist
# Initialize extensions

def create_app(config_name="default"):
    """Application factory function"""
    app = Flask(__name__)

    # Load configuration

    # Enable CORS
    # CORS(app, resources={r"/api/*": {"origins": "*"}})


    # load configuration from .env to app.config
    config.configure_app(app)

    # Initialize extensions with app
    db.init_app(app)
    jwt.init_app(app)



    cors = CORS(app, origins=[
        "http://localhost:5173", # Dev server
        "http://localhost:3000", # Production server (node server.js)
        "http://localhost:4173", # Production preview (npm run preview)
        "https://ralgazi.com"    # Live site url
    ], supports_credentials=True)
    

    models.setup_models(app)
    routes.setup_routes(app)

    # debug print all registered API routes
    with app.test_request_context():
        for rule in app.url_map.iter_rules():
            print(f"Endpoint: {rule.endpoint}, Methods: {rule.methods}, Rule: {rule}")
    # Register blueprints
    # from server.routes import api_bp
    # app.register_blueprint(api_bp, url_prefix='/api')

    #JWT Code
        # load user
    @jwt.user_lookup_loader
    def user_lookup_callback(_jwt_headers, jwt_data):
        print(jwt_data)
        identity = jwt_data["sub"]

        return User.query.filter_by(email=identity).one_or_none()

    # additional claims

    @jwt.additional_claims_loader
    def make_additional_claims(identity):
        if identity == "janedoe123":
            return {"is_staff": True}
        return {"is_staff": False}

    # jwt error handlers

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_data):
        print("Token has expired....")
        response = jsonify({"message": "Token has expired", "error": "token_expired"})

        unset_jwt_cookies(response)
        return response, 401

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


main_app = create_app()

def main():
    """
    Entry point for our program, sets up and configures the app
    and loads any ORM models for our database along with registering
    route functions for our API
    """
    main_app.run(debug=True)

if __name__ == '__main__':
    main()
