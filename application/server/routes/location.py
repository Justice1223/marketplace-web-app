from . import api_bp

from ..models import Location
from ..utils import list_response

@api_bp.get("/locations")
def get_all_locations():
    return list_response(Location.query.all())
