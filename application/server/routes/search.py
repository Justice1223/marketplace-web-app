from flask import request
from . import api_bp


@api_bp.get("/search")
def get_search_results():
    query_string = request.args.get("q")
    category_filter = request.args.get("c")
    price_filter = request.args.get("p")

    pass
