from flask import Blueprint, jsonify
auth_bp = Blueprint('auth',__name__)

#test

@auth_bp.route('auth/register')
def registerabc():
    return jsonify("{'message': 'you have successfully registered'}")
