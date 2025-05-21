from ..extensions import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime


class User(db.Model):
    __tablename__ = 'User'
    __table_args__ = (
        db.CheckConstraint("(`email` like _utf8mb4'%@%.%')"),
        db.CheckConstraint("(`registration_flag` in (_utf8mb4'Y',_utf8mb4'N'))")
    )

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50))
    profile_avatar = db.Column(db.String(255))
    registration_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    registration_flag = db.Column(db.String(1), nullable=False, server_default=db.FetchedValue())
    user_rating_buyer = db.Column(db.Numeric(3, 2), server_default=db.FetchedValue())
    user_rating_seller = db.Column(db.Numeric(3, 2), server_default=db.FetchedValue())
    start_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    end_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    password = db.Column(db.String(255), server_default=db.FetchedValue())


    blacklisted = set(["password"])

    def __repr__(self):
        return f"<User(username:{self.username}>"

    def __str__(self):
        return f"<User(username:{self.username}>"

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        print(f"Plain pass: {password}")
        print(f"db pass: {self.password}\nlc pass: {password}")
        return check_password_hash(self.password, password)

    @classmethod
    def get_user_by_email(cls, email):
        return cls.query.filter_by(email=email).first()

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

