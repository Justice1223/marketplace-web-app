from . import api_bp
from ..models import User
from ..utils import single_response
from ..extensions import db

@api_bp.get("/user/<int:id>")
def get_user_by_id(id: int):
    return single_response(db.session.get_one(User, id), exclude=set([
        "password",
        "password_hint"
    ]))

#TODO: This route requires user AUTH
# @api_bp.delete("/user/<int:id>"):
# def delete_user_by_id(id: int):
#     pass
