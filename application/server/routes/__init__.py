"""
Root file for the views module of our application.
Mainly, this contains the blueprint that we use to register route functions.
"""

from flask import Blueprint, Flask, make_response
from flask_wtf import CSRFProtect

csrf = CSRFProtect()

api_bp = Blueprint("views", __name__, url_prefix="/api")

from . import auth
from . import listing
from . import category
from . import user
from . import search
from . import location
from . import error
from . import csrf_token
from . import messages

@api_bp.route("/health", methods=["GET"])
def check_health():
    """
    Basic health checker,
    Should always return a simple status message response so long as 
    we setup our modules correctly!
    """

    return make_response("Everything works!!!!"), 200

def setup_routes(main_app: Flask):
    """ Setup function for the the views package
    All this does is register our views blueprint to the main application
    """

    csrf.init_app(main_app)
    main_app.register_blueprint(api_bp)
