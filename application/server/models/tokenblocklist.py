from ..extensions import db

class TokenBlocklist(db.Model):
    id = db.Column(db.Integer(), primary_key=True, nullable=False)
    jti = db.Column(db.String(2048), nullable=True)

    def __repr__(self):
        return f"<Token {self.jti}>"
    
    def save(self):
        db.session.add(self)
        db.session.commit()
