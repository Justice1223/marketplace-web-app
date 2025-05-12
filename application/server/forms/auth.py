from flask_wtf import FlaskForm
from wtforms import BooleanField, EmailField, PasswordField, ValidationError
from wtforms import validators

class LoginForm(FlaskForm):
    email = EmailField("email", validators=[
        validators.input_required(),
    ])

    password = PasswordField("password", validators=[
        validators.input_required(),
    ])

    def validate_email(form, field):
        if not field.data.endswith("@sfsu.edu"):
            raise ValidationError("Must be an SFSU email")


class RegisterForm(FlaskForm):
    email = EmailField("email", validators=[
        validators.input_required(),
    ])

    password = PasswordField("password", validators=[
        validators.input_required(),
        validators.length(8, 40)
    ])

    verify_password = PasswordField("verify_password", validators=[
        validators.input_required(),
        validators.equal_to("password")
    ])

    accepted_terms = BooleanField("accepted_terms", validators=[
        validators.data_required()
    ])

