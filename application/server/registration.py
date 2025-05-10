"""
File Name: registration.py
Creator: Zari Haidarian
Authors: Zari Haidarian, Nipun Tanejaref
Description: Log in and registration authentication handled
"""
# Import necessary modules from Flask and other libraries
from flask import Flask, request, jsonify
from auth import auth_bp
from models import User
from extensions import db
# Initialize Flask app
app = Flask(__name__)

# TODO: create seperat __init__ for app initialisation
from config import config_by_name
config_name = "default"
app.config.from_object(config_by_name[config_name])

# Initialise db
db.init_app(app)

# Initialise blueprint
# app.register_blueprint(auth_bp,url_prefix='/auth')


# Login route
@app.route("/api/login", methods=["POST"])
def login():
    # Get JSON data from the request
    data = request.get_json()

    # Validate the required fields are in the request
    if "email" not in data or "password" not in data:
        return jsonify({"invalid-element": "email/password required"}), 400

    email = data["email"]
    password = data["password"]

    # Make sure email and password format is valid
    if "sfsu.edu" not in email:
        return jsonify({"invalid-element": "email"}), 400
    if len(password) < 8:
        return jsonify({"invalid-element": "password"}), 400

    # Print info (change later)
    print(f"Login Email: {email}, Password: {password}")
    return jsonify({"message": "Login successful"}), 200


# Registration route
@app.route("/api/register", methods=["POST"])
def register():
    # Get JSON data from the request
    data = request.get_json()

    # Validate the required fields are in the request
    if "email" not in data:
        return jsonify({"invalid-element": "email required"}), 400
    if "password" not in data:
        return jsonify({"invalid-element": "password required"}), 400
    if "retyped-password" not in data:
        return jsonify({"invalid-element": "retyped password required"}), 400
    if "terms-accepted" not in data:
        return jsonify({"invalid-element": "terms accepted required"}), 400

    data_email = data["email"]
    data_password = data["password"]
    data_retyped_password = data["retyped-password"]
    data_terms_accepted = data["terms-accepted"]

    # Make sure email and password format is valid
    if "sfsu.edu" not in data_email:
        return jsonify({"invalid-element": "email"}), 400
    if len(data_password) < 8:
        return jsonify({"invalid-element": "password"}), 400

    #  Make sure that retyped password matches
    if data_password != data_retyped_password:
        return jsonify({"invalid-element": "retyped-password"}), 400

    # Validate terms accepted
    if not data_terms_accepted:
        return jsonify({"invalid-element": "terms-accepted"}), 400

    # Print
    print(f"Registration attempt for {data_email}, Terms Accepted: {data_terms_accepted}")

    # Below code checks if the user already exists 
    # TODO: Notify team that User table does not insert any records for unregistered users, s
    # below code assumes only registered users exist while validating existing users. In case we need
    # complex session maintainence for unregistered user, we will update below logic.
    user = User.get_user_by_email(email = data_email)
    if user is not None:
        return jsonify({"error": "User already exists! Please sign in instead"}), 409

    # Adding new user creds
    new_user = User(
        username = data_email.replace("@sfsu.edu",""),
        email = data_email,
        first_name = data_email.replace("@sfsu.edu",""),
        registration_flag = "Y"
    )

    new_user.set_password(password = data_password)
    new_user.save()

    return jsonify({"message": "Registration successful"}), 201


if __name__ == '__main__':
    app.run(debug=True)
