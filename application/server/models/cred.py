from ..extensions import db

class Cred(db.Model):
    __tablename__ = 'Creds'

    cred_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    password_hint = db.Column(db.String(255))

    user = db.relationship('User', primaryjoin='Cred.user_id == User.user_id', backref='creds')

    def __repr__(self):
        return f"<Creds (email:'\{self.email}'\)>"


    def __str__(self):
        return f"<Creds (email:'\{self.email}'\)>"
        
