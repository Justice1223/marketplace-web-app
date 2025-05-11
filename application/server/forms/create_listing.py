from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed
from wtforms import FileField, FloatField, SelectField, StringField, TextAreaField, ValidationError, validators

from ..models import db, Category

class CreateListingForm(FlaskForm):
    prod_name = StringField("name", validators=[
        validators.input_required(),
        validators.length(4, 100)
    ])

    category_id = SelectField("category", validators=[
        validators.input_required(),
    ])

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

    def validate_category_id(form, field):
        try:
            db.session.get_one(Category, field.data)
        except:
            raise ValidationError("Invalid category id")
