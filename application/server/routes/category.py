
from . import api_bp

from ..models import Category 
from ..utils import list_response, single_response

from ..extensions import db

@api_bp.get("/categories/<int:id>")
def get_category(id: int):
    return single_response(db.session.get_one(Category, id))

@api_bp.get("/categories")
def get_all_categories():
    return list_response(Category.query.all())
