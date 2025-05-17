from . import api_bp

from ..models import Location
from ..utils import list_response, single_response

from ..extensions import db

@api_bp.get("/location/all")
def get_all_locations():
    return list_response(Location.query.all())

@api_bp.get("/location/<int:id>")
def get_location_by_id(id: int):
    return single_response(db.session.get_one(Location, id))
