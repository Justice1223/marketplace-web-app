from flask import jsonify, make_response, request
from . import api_bp
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt,
    current_user,
    get_jwt_identity,
    set_access_cookies,
    set_refresh_cookies,
    unset_jwt_cookies,
    verify_jwt_in_request,
)
# from models import User, TokenBlocklist
from ..models import Listing, User, TokenBlocklist


from ..extensions import db

from ..forms import LoginForm, RegisterForm

from ..utils import form_errors_response, redirect_response, save_image

# CREATE
# NOTE: Will require AUTH
# OTHER NOTE: Would not recommend testing anything other than Reading routes
# with production DB
@api_bp.post("/auth/login")
def login():
    print(request.form)
    form = LoginForm()
    # Get JSON data from the request
    # Make sure email and password format is valid
    if not form.validate_on_submit():
        return form_errors_response(form)


    # Below code checks if the user exists
    user = User.get_user_by_email(form.email.data)
    if user is not None:
        if user.check_password(form.password.data):
                access_token = create_access_token(identity=user.email)
                refresh_token = create_refresh_token(identity=user.email)
                
                response = jsonify({"message": "success"})
                set_access_cookies(response, access_token)
                set_refresh_cookies(response, refresh_token)

                return response, 200
            
    return  jsonify({"errors": ["email or password is incorrect"]}), 400


@api_bp.get("/auth/whoami")
@jwt_required(optional=True)
def whoami():
    print("Who dis guy")
    print(request.headers)
    print(get_jwt())
    if get_jwt_identity() == None:
        print("Phhh")
        return jsonify({
            "user_details": None
        })
    return jsonify(
        {
            "message": "message",
            "user_details": {
                "username": current_user.username,
                "email": current_user.email,
                "user_id": current_user.user_id,
            },
        }
    )

@api_bp.get("/auth/refresh")
@jwt_required(refresh=True)
def refresh_access():
    identity = get_jwt_identity()
    new_access_token = create_access_token(identity=identity)
    return jsonify({"access_token": new_access_token})


@api_bp.get('/auth/logout')
@jwt_required(verify_type=False) 
def logout_user():
    jwt = get_jwt()

    jti = jwt['jti']

    token_b = TokenBlocklist(jti=jti)

    token_b.save()

    response = jsonify({"message": "success"})
    unset_jwt_cookies(response)
    return response, 200


@api_bp.post('/auth/register')
def register():
    form = RegisterForm()
    # Get JSON data from the request
    if not form.validate_on_submit():
        return form_errors_response(form)

    # Print state log
    print(f"Registration attempt for {form.email}, Terms Accepted: {form.accepted_terms}")

    # Below code checks if the user already exists
    user = User.get_user_by_email(email = form.email)
    if user is not None:
        return jsonify({"error": "User already exists! Please sign in instead"}), 409

    # Adding new user creds
    new_user = User(
        username = form.email.data.replace("@sfsu.edu",""),
        email = form.email.data,
        first_name = form.email.data.replace("@sfsu.edu",""),
        registration_flag = "N"
    )

    new_user.set_password(password = form.password.data)
    new_user.save()

    access_token = create_access_token(identity=new_user.email)
    refresh_token = create_refresh_token(identity=new_user.email)
    
    response = jsonify({"message": "success"}) 
    set_access_cookies(response, access_token)
    set_refresh_cookies(response, refresh_token)

    return response, 200


