from flask import request
from . import api_bp

from ..models import Listing
from ..utils import list_response
from sqlalchemy import or_

from ..extensions import db

@api_bp.get("/search")
def get_search_results():
    query_string = request.args.get("q", "")
    category_filter = request.args.get("c", "")
    price_filter = request.args.get("p", "")


    filters = [
        Listing.verified == 'Y',
    ]

    if len(query_string) != 0:
        filters.append(   
            or_(
                Listing.prod_name.ilike(f"%{query_string}%"),
                Listing.header_text.ilike(f"%{query_string}%"),
                Listing.details_text.ilike(f"%{query_string}%")
            )
        )

    if len(category_filter) != 0:   
        categories = [int(c) for c in category_filter.split(',')]
        filters.append(Listing.category_id.in_(categories))
    
    if len(price_filter) != 0:
        price_range = [float(p) for p in price_filter.split('-')]
        filters.append(Listing.selling_price >= price_range[0])
        filters.append(Listing.selling_price < price_range[1])

    listing_matches = db.session.query(Listing).filter(*filters).all()

    return list_response(listing_matches)
