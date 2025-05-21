from ..extensions import db

class Category(db.Model):
    __tablename__ = 'Category'
    __table_args__ = (
        db.CheckConstraint("(`category_name` in (_utf8mb4'BOOKS',_utf8mb4'FURNITURE',_utf8mb4'ELECTRONICS',_utf8mb4'CLOTHES',_utf8mb4'GIFTCARDS',_utf8mb4'TICKETS',_utf8mb4'HYGIENE',_utf8mb4'FOOD',_utf8mb4'DIGITAL',_utf8mb4'SERVICES'))"),
    )

    category_id = db.Column(db.Integer, primary_key=True, unique=True)
    category_name = db.Column(db.String(50), nullable=False, unique=True)
    category_attribute = db.Column(db.JSON)
    category_symbol = db.Column(db.String(64), nullable=False, server_default=db.FetchedValue())

    def __repr__(self):
        return f"<Category('\{self.category_name}'\)>"
        

    def __str__(self):
        return f"<Category('\{self.category_name}'\)>"
        
