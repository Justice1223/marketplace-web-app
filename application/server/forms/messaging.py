
from flask_wtf import FlaskForm
from wtforms_sqlalchemy.fields import QuerySelectField
from wtforms import validators, TextAreaField, BooleanField

from ..models import  User, Listing, Location, Message

#Note: This form will just consist of an accept/response option
# and that's it

def user_query_factory():
    return User.query.all()

def listing_query_factory():
    return Listing.query.all()

def location_query_factory():
    return Location.query.all()

def message_query_factory():
    return Message.query.all()

class ResponseForm(FlaskForm):
    accepted = BooleanField("accepted", validators=[
        validators.input_required()
    ])

    message = QuerySelectField("message", validators=[
        validators.input_required()
    ], query_factory=message_query_factory)

class ContactForm(FlaskForm):
    reciever = QuerySelectField("reciever", validators=[
        validators.input_required()
    ], query_factory=user_query_factory)

    sender = QuerySelectField("sender", validators=[
        validators.input_required()
    ], query_factory=user_query_factory)   

    listing = QuerySelectField("listing", validators=[
        validators.input_required()
    ], query_factory=listing_query_factory)

    location = QuerySelectField("location", validators=[
        validators.input_required()
    ], query_factory=location_query_factory)

    message_text = TextAreaField("message_text", validators=[
        validators.input_required(),
        validators.Length(min=10)
    ])