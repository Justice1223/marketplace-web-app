
from . import api_bp
from ..models import Message

from ..utils import single_response, list_response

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
def add_new_message():
    """ creates a new message using the prsvided form data and adds it to the database after performing validation

    This is a basic POST route that should create and add a new instance of a message to the dababase,
    provided that validation succeeds (i.e the request's form data is valid)
    """
    pass


@api_bp.get("/message/user/<int:id>")
def messages_for_user(id: int):
    return list_response(Message.query.filter(Message.receiver_id == id))


