from . import api_bp
from ..models import Message

from ..utils import single_response, list_response, form_errors_response
from ..forms import ContactForm
from ..extensions import db

from flask_jwt_extended import jwt_required, current_user
from flask import jsonify, request
from sqlalchemy.orm import joinedload

"""
Crud routes for messaging
- GET message by ID
- GET all messages for a specific sender
- GET all messages for a specific reciever
- POST create new message from a CreateMessage form
- PUT set accept/deny field in message instance by ID
- DELETE destroy message by id
"""


@api_bp.get("/message/<int:id>")
def message_by_id(id: int):
    """ fetches a message using the given id and returns it as a response

    This is a basic GET route that should select a single message from the database
    by it's primary key using the provided route parameter as the value to select for
    This function should then return the selected DB item to the requester as a HTTP JSON
    response.

    """
    return single_response(Message.query.get(id))

@api_bp.post("/message")
@jwt_required()
def add_new_message():
    """ creates a new message using the prsvided form data and adds it to the database after performing validation

    This is a basic POST route that should create and add a new instance of a message to the dababase,
    provided that validation succeeds (i.e the request's form data is valid)
    """
    form = ContactForm()
    if not form.validate_on_submit():
        return form_errors_response(form)
    
    if current_user.user_id != form.sender.data.user_id:
        return jsonify({"errors": {"general": ["Invalid sender ID"]}}), 400
    
    new_message = Message()
    form.populate_obj(new_message)

    new_message.sender_id = form.sender.data.user_id
    new_message.receiver_id = form.reciever.data.user_id
    new_message.listing_id = form.listing.data.listing_id

    db.session.add(new_message)
    db.session.commit()

    return jsonify({"message": "success"}), 200
    
@api_bp.put("/message/<int:id>")
@jwt_required()
def respond_message(id: int):
    message = Message.query.get(id)
    if not message:
        return jsonify({"error": "Message not found"}), 404
    
    if current_user.user_id != message.receiver_id:
        return jsonify({"error": "Unauthorized"}), 403
    
    data = request.get_json()
    if 'accepted' not in data:
        return jsonify({"error": "Missing accepted field"}), 400
    
    message.is_read = 1 if data['accepted'] else 2
    db.session.commit()
    return jsonify({"message": "success"}), 200

@api_bp.get("/message/user/<int:id>")
def messages_for_user(id: int):
    return list_response(Message.query.filter(Message.receiver_id == id))

@api_bp.get("/message/user/from/<int:id>")
def messages_from_user(id:int):
    print(type(Message.sender))
    return list_response(Message.query.filter(Message.sender_id == id).options(
        joinedload(Message.listing),
        joinedload(Message.receiver),
        joinedload(Message.sender),
        joinedload(Message.location),
    ).all())

@api_bp.delete("/message/<int:id>")
@jwt_required()
def delete_message(id: int):
    message = Message.query.get(id)
    if not message:
        return jsonify({"error": "Message not found"}), 404
    
    if current_user.user_id != message.sender_id:
        return jsonify({"error": "Unauthorized"}), 403
    
    db.session.delete(message)
    db.session.commit()
    return jsonify({"message": "success"}), 200
