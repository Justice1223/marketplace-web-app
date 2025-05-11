from flask import jsonify, request, make_response
from . import api_bp

from ..models import Listing
from ..models.database import db

# READ
@api_bp.get("/listing/<int:id>")
def get_listing(id: int):
    return jsonify(db.session.get_one(Listing, id).to_dict()), 200

# CREATE
# NOTE: Will require AUTH
@api_bp.post("/listing")
def create_listing():
    print(request.form)
    print(request.files)
    return make_response("Nope"), 200

# UPDATE
# NOTE: Will require AUTH

# DELETE
# NOTE: Will require AUTH
