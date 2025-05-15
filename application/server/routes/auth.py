from flask import jsonify, request
from . import api_bp
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt,
    current_user,
    get_jwt_identity,
)
# from models import User, TokenBlocklist
from ..models import Listing, User, TokenBlocklist


from ..models.database import db

from ..forms import LoginForm, RegisterForm

from ..utils import form_errors_response, redirect_response, save_image

# CREATE
# NOTE: Will require AUTH
# OTHER NOTE: Would not recommend testing anything other than Reading routes
# with production DB
@api_bp.post("/api/login")
def login():
    form = LoginForm()
    # Get JSON data from the request
    if not form.validate_on_submit():
        return form_errors_response(form)

    data_email = form.email
    data_password = form.password

    # Make sure email and password format is valid
    if "sfsu.edu" not in data_email:
        return jsonify({"invalid-element": f"{data_email}"}), 400
    if len(data_password) < 8:
        return jsonify({"invalid-element": f"{data_password}"}), 400

    # Below code checks if the user exists
    user = User.get_user_by_email(email = data_email)
  
    if user is not None:
        if user.check_password(data_password):
                access_token = create_access_token(identity=user.email)
                refresh_token = create_refresh_token(identity=user.email)

                return jsonify({
                                    "message": "Login successful",
                                    "tokens": {
                                        "access": access_token,
                                        "refresh": refresh_token
                                    }
                                    }), 200
        else:
            return jsonify({"message": f"Incorrect Password. Hint: {user.password_hint}"}), 400
            
    else:
        return  jsonify({"message": "User does not exist, Please Sign Up"}), 400


@api_bp.get("/api/whoami")
@jwt_required()
def whoami():
    return jsonify(
        {
            "message": "message",
            "user_details": {
                "username": current_user.username,
                "email": current_user.email,
            },
        }
    )

@api_bp.get("/api/refresh")
@jwt_required(refresh=True)
def refresh_access():
    identity = get_jwt_identity()
    new_access_token = create_access_token(identity=identity)
    return jsonify({"access_token": new_access_token})


@api_bp.get('/api/logout')
@jwt_required(verify_type=False) 
def logout_user():
    jwt = get_jwt()

    jti = jwt['jti']
    token_type = jwt['type']

    token_b = TokenBlocklist(jti=jti)

    token_b.save()

    return jsonify({"message": f"{token_type} token revoked successfully"}) , 200


@api_bp.post('/api/register')
def register():
    # Get JSON data from the request
    data = request.get_json()

    form = RegisterForm()
    # Get JSON data from the request
    if not form.validate_on_submit():
        return form_errors_response(form)

    data_email = form.email
    data_password = form.password
    data_retyped_password = form.verify_password
    data_terms_accepted = form.accepted_terms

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

    # Print state log
    print(f"Registration attempt for {data_email}, Terms Accepted: {data_terms_accepted}")

    # Below code checks if the user already exists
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

