from . import api_bp

from flask import jsonify
import sqlalchemy

@api_bp.errorhandler(404)
def not_found_error(_):
    return jsonify({"error":"404 Not found"}), 404

@api_bp.errorhandler(sqlalchemy.orm.exc.NoResultFound)
def no_db_result_found(_):
    return jsonify({"error": "404 Not found (ORM specific version)"}), 404
