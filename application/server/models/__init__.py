from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from extensions import db

class User(db.Model):
    __tablename__ = 'User'
    __table_args__ = (
        db.CheckConstraint("(`email` like _utf8mb4'%@%.%')"),
        db.CheckConstraint("(`registration_flag` in (_utf8mb4'Y',_utf8mb4'N'))")
    )

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    password_hint = db.Column(db.String(255))
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50))
    profile_avatar = db.Column(db.String(255))
    registration_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    registration_flag = db.Column(db.String(1), nullable=False, server_default=db.FetchedValue())
    user_rating_buyer = db.Column(db.Numeric(3, 2), server_default=db.FetchedValue())
    user_rating_seller = db.Column(db.Numeric(3, 2), server_default=db.FetchedValue())
    start_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    end_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())


    def __repr__(self):
        return f"<User(username:({self.username})>"
        pass

    def __str__(self):
        return f"<User(username:({self.username})>"
        pass

    def set_password(self, password, hint = None):
        self.password = generate_password_hash(password)
        self.password_hint = hint


    def check_password(self, password):
        return check_password_hash(self.password, password)

    @classmethod
    def get_user_by_email(cls, email):
        return cls.query.filter_by(email=email).first()
    
    @classmethod
    def get_hint_by_email(cls, email):
        return cls.query(cls.password_hint).filter_by(email=email).first()

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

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
        return f"<Category({self.category_name})>"
        

    def __str__(self):
        return f"<Category({self.category_name})>"
        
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

    delivery_loc = db.relationship('Location', primaryjoin='Listing.delivery_loc_id == Location.location_id', backref='location_listings')
    pickup_loc = db.relationship('Location', primaryjoin='Listing.pickup_loc_id == Location.location_id', backref='location_listings_0')
    prod = db.relationship('Product', primaryjoin='Listing.prod_id == Product.prod_id', backref='listings')
    seller = db.relationship('User', primaryjoin='Listing.seller_id == User.user_id', backref='listings')

    def __repr__(self):
        return f"<Listing({self.header_text})>"
        

    def __str__(self):
        return f"<Listing({self.header_text})>"
        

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
        return f"<Product({self.username})>"

    def __str__(self):
        return f"<Product({self.username})>"
        
