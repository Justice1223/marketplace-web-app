from flask import jsonify

from . import api_bp

from ..models import Listing
from ..extensions import db

from ..forms import CreateListingForm

from ..utils import form_errors_response, redirect_response, save_image, list_response
# READ
@api_bp.get("/listing/<int:id>")
def get_listing(id: int):
    return jsonify(db.session.get_one(Listing, id).to_dict()), 200

@api_bp.get("/listing/user/<int:id>")
def get_listings_for_user(id: int):
    return list_response(Listing.query.filter(Listing.seller_id == id).all())
# CREATE
# NOTE: Will require AUTH
# OTHER NOTE: Would not recommend testing anything other than Reading routes
# with production DB
@api_bp.post("/listing")
def create_listing():
    form = CreateListingForm()

    if not form.validate_on_submit():
        return form_errors_response(form)

    new_listing = Listing()
    form.populate_obj(new_listing)
    save_image(form.prod_images.data)

    #Note: This is a test seller ID (Do update this later when auth is required on this route)
    new_listing.seller_id = 11
    new_listing.prod_id = 1

    db.session.add(new_listing)
    db.session.commit()

    return redirect_response(f"/listing/{new_listing.listing_id}")


# UPDATE
# NOTE: Will require AUTH

# DELETE
# NOTE: Will require AUTH
