

from flask import jsonify

def to_dict(item, exclude: set[str] = set()):
    return {c.name: getattr(item, c.name) for c in item.__table__.columns if c.name not in exclude }

def list_response(query_result, exclude: set[str] = set()):
    return jsonify([to_dict(r, exclude) for r in query_result]), 200

def single_response(query_result, exclude: set[str] = set()):
    return jsonify(to_dict(query_result, exclude)), 200
