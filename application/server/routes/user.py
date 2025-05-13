from . import api_bp
from ..models import User, db
from ..utils import single_response

@api_bp.get("/user/<int:id>")
def get_user_by_id(id: int):
    return single_response(db.session.get_one(User, id))
