from ..extensions import db

class Location(db.Model):
    __tablename__ = 'Location'

    location_id = db.Column(db.Integer, primary_key=True)
    location_name = db.Column(db.String(100), nullable=False, unique=True)
    longitude = db.Column(db.Numeric(20, 10), nullable=False)
    latitude = db.Column(db.Numeric(20, 10), nullable=False)

    def __repr__(self):
        return f"<Location('\{self.location_name}'\)>"
        

    def __str__(self):
        return f"<Location('\{self.location_name}'\)>"
        
