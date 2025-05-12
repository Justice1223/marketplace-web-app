from flask import jsonify, make_response
from . import api_bp

from ..models import Listing
from ..models.database import db

from ..forms import CreateListingForm
# READ
@api_bp.get("/listing/<int:id>")
def get_listing(id: int):
    return jsonify(db.session.get_one(Listing, id).to_dict()), 200

# CREATE
# NOTE: Will require AUTH
# OTHER NOTE: Would not recommend testing anything other than Reading routes
# with production DB
@api_bp.post("/listing")
def create_listing():
    form = CreateListingForm()

    if not form.validate_on_submit():
        print(form.errors)
        return make_response("Bad form"), 400
    return make_response("Nope"), 200

# UPDATE
# NOTE: Will require AUTH

# DELETE
# NOTE: Will require AUTH
