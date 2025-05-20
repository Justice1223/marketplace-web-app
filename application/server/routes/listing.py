from flask import jsonify, request
from flask_jwt_extended import current_user, jwt_required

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
@jwt_required()
def create_listing():
    form = CreateListingForm()

    if not form.validate_on_submit():
        return form_errors_response(form)

    new_listing = Listing()
    form.populate_obj(new_listing)
    
    new_listing.seller_id = current_user.user_id
    new_listing.prod_id = 1 # this is not used for anything it is just a required FK for our listing table
    # First save to get the ID
    db.session.add(new_listing)
    db.session.commit()
    
    # Now save the image with the actual ID
    new_listing.prod_images = save_image("listing", new_listing.listing_id, form.prod_images.name, request)
    
    # Update the listing with the image path
    db.session.commit()

    #Note: This is a test seller ID (Do update this later when auth is required on this route)

    return jsonify({
        "listing_id": new_listing.listing_id
    })


# UPDATE
# NOTE: Will require AUTH

# DELETE
# NOTE: Will require AUTH
