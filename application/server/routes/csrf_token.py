from flask import request
from flask_wtf.csrf import generate_csrf
from . import api_bp


@api_bp.after_request
def set_csrf_cookie(response):
    if not request.cookies.get('csrf_token'):   
        print("Dumping a CSRF cookie thing")
        response.set_cookie(
            'csrf-token',
            generate_csrf(),
            secure=False,
            httponly=False,
            samesite='Lax'
        )

    return response
