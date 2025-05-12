from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed
from wtforms import FileField, FloatField, StringField, TextAreaField, ValidationError, validators
from wtforms_sqlalchemy.fields import QuerySelectField

from ..models import Category


def category_options_factory():
    return Category.query.all()

class CreateListingForm(FlaskForm):
    prod_name = StringField("name", validators=[
        validators.input_required(),
        validators.length(4, 100)
    ])

    category_id = QuerySelectField("category", validators=[
        validators.input_required(),
    ], query_factory=category_options_factory)

    selling_price = FloatField("price", validators=[
        validators.input_required(),
    ])

    header_text = StringField("header", validators=[
        validators.input_required(),
        validators.length(6, 200),
    ])

    details_text = TextAreaField("description", validators=[
        validators.optional(),
    ])

    prod_images = FileField("images", validators=[
        FileAllowed(["jpg", "png", "svg"]),
    ])
