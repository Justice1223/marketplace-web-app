from ..extensions import db

class Product(db.Model):
    __tablename__ = 'Product'

    prod_id = db.Column(db.Integer, primary_key=True)
    prod_name = db.Column(db.String(100), nullable=False)
    category_id = db.Column(db.ForeignKey('Category.category_id', ondelete='RESTRICT'), nullable=False, index=True)
    tags = db.Column(db.Text)
    start_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    end_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())

    category = db.relationship('Category', primaryjoin='Product.category_id == Category.category_id', backref='products')

    def __repr__(self):
        return f"<User(username:'\{self.username}'\)>"
        pass

    def __str__(self):
        return f"<User(username:'\{self.username}'\)>"
        pass
