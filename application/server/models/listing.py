from ..extensions import db

class Listing(db.Model):
    __tablename__ = 'Listing'
    __table_args__ = (
        db.CheckConstraint('((`discount` >= 0) and (`discount` <= 100))'),
        db.CheckConstraint('(`inventory_count` >= 0)'),
        db.CheckConstraint("(`pickup_delivery_flag` in (_utf8mb4'PICKUP',_utf8mb4'DELIVERY',_utf8mb4'BOTH'))"),
        db.CheckConstraint("(`prod_condition` in (_utf8mb4'NEW',_utf8mb4'LIKE_NEW',_utf8mb4'GOOD',_utf8mb4'FAIR',_utf8mb4'POOR'))"),
        db.CheckConstraint('(`selling_price` >= 0)'),
        db.CheckConstraint("(`verified` in (_utf8mb4'Y',_utf8mb4'N'))")
    )

    listing_id = db.Column(db.Integer, primary_key=True)
    seller_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, index=True)
    prod_id = db.Column(db.ForeignKey('Product.prod_id', ondelete='RESTRICT'), nullable=False, index=True)
    prod_images = db.Column(db.Text)
    inventory_count = db.Column(db.Integer, nullable=False, server_default=db.FetchedValue())
    selling_price = db.Column(db.Numeric(10, 2), nullable=False)
    discount = db.Column(db.Numeric(5, 2), server_default=db.FetchedValue())
    header_text = db.Column(db.String(200), nullable=False)
    details_text = db.Column(db.Text)
    prod_attribute = db.Column(db.JSON)
    pickup_delivery_flag = db.Column(db.String(10))
    pickup_loc_id = db.Column(db.ForeignKey('Location.location_id', ondelete='SET NULL'), index=True)
    delivery_loc_id = db.Column(db.ForeignKey('Location.location_id', ondelete='SET NULL'), index=True)
    verified = db.Column(db.String(1), server_default=db.FetchedValue())
    prod_condition = db.Column(db.String(20))
    listing_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    start_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    end_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    category_id = db.Column(db.ForeignKey('Category.category_id', ondelete='RESTRICT'), index=True)
    prod_name = db.Column(db.String(100))

    delivery_loc = db.relationship('Location', primaryjoin='Listing.delivery_loc_id == Location.location_id', backref='location_listings')
    pickup_loc = db.relationship('Location', primaryjoin='Listing.pickup_loc_id == Location.location_id', backref='location_listings_0')
    prod = db.relationship('Product', primaryjoin='Listing.prod_id == Product.prod_id', backref='listings')
    seller = db.relationship('User', primaryjoin='Listing.seller_id == User.user_id', backref='listings')
    category = db.relationship('Category', primaryjoin='Listing.category_id == Category.category_id', backref='listings')

    def __repr__(self):
        return f"<Listing('\{self.header_text}'\)>"
        

    def __str__(self):
        return f"<Listing('\{self.header_text}'\)>"

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
