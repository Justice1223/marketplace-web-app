import os
from flask import jsonify

def to_dict(item, exclude: set[str] = set(), include_relationships: bool = True):
    if hasattr(item, "blacklisted"):
        exclude |= item.blacklisted
    result = {
        c.name: getattr(item, c.name)
        for c in item.__table__.columns
        if c.name not in exclude
    }

    if include_relationships:
        for rel in item.__mapper__.relationships:
            if rel.key not in exclude:
                value = getattr(item, rel.key)
                if value is None:
                    result[rel.key] = None
                elif rel.uselist:
                    result[rel.key] = [to_dict(i, exclude, include_relationships=False) for i in value]
                else:
                    result[rel.key] = to_dict(value, exclude, include_relationships=False)

    return result

def list_response(query_result, exclude: set[str] = set()):
    return jsonify([to_dict(r, exclude) for r in query_result]), 200

def single_response(query_result, exclude: set[str] = set()):
    return jsonify(to_dict(query_result, exclude)), 200

def form_errors_response(item):
    return jsonify({"errors": item.errors}), 400

def redirect_response(route):
    return jsonify({"goto": route}), 200

def save_image(base, id, form_file_name, form):
    path = f"resources/images/{base}/{id}/"
    
    # Create directory if it doesn't exist
    os.makedirs(path, exist_ok=True)
    
    # Get the file from form.files
    file = form.files[form_file_name]
    
    # Get the filename from the file
    filename = file.filename
    
    # Create full path for the new file
    full_path = os.path.join(path, filename)
    
    # Save the file
    file.save(full_path)
    
    return os.path.join(f"{base}/{id}", filename)
