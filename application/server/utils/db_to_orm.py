# coding: utf-8
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Category(db.Model):
    __tablename__ = 'Category'
    __table_args__ = (
        db.CheckConstraint("(`category_name` in (_utf8mb4'BOOKS',_utf8mb4'FURNITURE',_utf8mb4'ELECTRONICS',_utf8mb4'CLOTHES',_utf8mb4'GIFTCARDS',_utf8mb4'TICKETS',_utf8mb4'HYGIENE',_utf8mb4'FOOD',_utf8mb4'DIGITAL',_utf8mb4'SERVICES'))"),
    )

    category_id = db.Column(db.Integer, primary_key=True, unique=True)
    category_name = db.Column(db.String(50), nullable=False, unique=True)
    category_attribute = db.Column(db.JSON)
    category_symbol = db.Column(db.String(64), nullable=False, server_default=db.FetchedValue())



class Cred(db.Model):
    __tablename__ = 'Creds'

    cred_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    password_hint = db.Column(db.String(255))

    user = db.relationship('User', primaryjoin='Cred.user_id == User.user_id', backref='creds')



t_FullMarketPlaceView = db.Table(
    'FullMarketPlaceView',
    db.Column('listing_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('prod_images', db.Text),
    db.Column('header_text', db.String(200)),
    db.Column('details_text', db.Text),
    db.Column('selling_price', db.Numeric(10, 2)),
    db.Column('discount', db.Numeric(5, 2), server_default=db.FetchedValue()),
    db.Column('prod_condition', db.String(20)),
    db.Column('listing_date', db.DateTime, server_default=db.FetchedValue()),
    db.Column('verified', db.String(1), server_default=db.FetchedValue()),
    db.Column('pickup_delivery_flag', db.String(10)),
    db.Column('prod_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('prod_name', db.String(100)),
    db.Column('tags', db.Text),
    db.Column('category_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('category_name', db.String(50)),
    db.Column('category_attribute', db.JSON),
    db.Column('category_symbol', db.String(64), server_default=db.FetchedValue()),
    db.Column('seller_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('seller_username', db.String(50)),
    db.Column('seller_email', db.String(100)),
    db.Column('user_rating_seller', db.Numeric(3, 2), server_default=db.FetchedValue()),
    db.Column('pickup_location_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('pickup_location_name', db.String(100)),
    db.Column('pickup_longitude', db.Numeric(20, 10)),
    db.Column('pickup_latitude', db.Numeric(20, 10)),
    db.Column('delivery_location_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('delivery_location_name', db.String(100)),
    db.Column('delivery_longitude', db.Numeric(20, 10)),
    db.Column('delivery_latitude', db.Numeric(20, 10)),
    db.Column('message_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('sender_id', db.Integer),
    db.Column('receiver_id', db.Integer),
    db.Column('message_text', db.Text),
    db.Column('sent_at', db.DateTime, server_default=db.FetchedValue()),
    db.Column('is_read', db.Integer, server_default=db.FetchedValue())
)



t_FullMarketPlaceView_dev = db.Table(
    'FullMarketPlaceView_dev',
    db.Column('listing_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('header_text', db.String(200)),
    db.Column('details_text', db.Text),
    db.Column('selling_price', db.Numeric(10, 2)),
    db.Column('discount', db.Numeric(5, 2), server_default=db.FetchedValue()),
    db.Column('prod_condition', db.String(20)),
    db.Column('listing_date', db.DateTime, server_default=db.FetchedValue()),
    db.Column('verified', db.String(1), server_default=db.FetchedValue()),
    db.Column('pickup_delivery_flag', db.String(10)),
    db.Column('prod_images', db.Text),
    db.Column('prod_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('prod_name', db.String(100)),
    db.Column('tags', db.Text),
    db.Column('category_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('category_name', db.String(50)),
    db.Column('category_attribute', db.JSON),
    db.Column('seller_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('profile_avatar', db.String(255)),
    db.Column('seller_username', db.String(50)),
    db.Column('seller_email', db.String(100)),
    db.Column('user_rating_seller', db.Numeric(3, 2), server_default=db.FetchedValue()),
    db.Column('pickup_location_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('pickup_location_name', db.String(100)),
    db.Column('pickup_longitude', db.Numeric(20, 10)),
    db.Column('pickup_latitude', db.Numeric(20, 10)),
    db.Column('delivery_location_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('delivery_location_name', db.String(100)),
    db.Column('delivery_longitude', db.Numeric(20, 10)),
    db.Column('delivery_latitude', db.Numeric(20, 10)),
    db.Column('message_id', db.Integer, server_default=db.FetchedValue()),
    db.Column('sender_id', db.Integer),
    db.Column('receiver_id', db.Integer),
    db.Column('message_text', db.Text),
    db.Column('sent_at', db.DateTime, server_default=db.FetchedValue()),
    db.Column('is_read', db.Integer, server_default=db.FetchedValue())
)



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



class Location(db.Model):
    __tablename__ = 'Location'

    location_id = db.Column(db.Integer, primary_key=True)
    location_name = db.Column(db.String(100), nullable=False, unique=True)
    longitude = db.Column(db.Numeric(20, 10), nullable=False)
    latitude = db.Column(db.Numeric(20, 10), nullable=False)



class Message(db.Model):
    __tablename__ = 'Message'

    message_id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, index=True)
    receiver_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, index=True)
    listing_id = db.Column(db.ForeignKey('Listing.listing_id', ondelete='CASCADE'), nullable=False, index=True)
    message_text = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    is_read = db.Column(db.Integer, server_default=db.FetchedValue())

    listing = db.relationship('Listing', primaryjoin='Message.listing_id == Listing.listing_id', backref='messages')
    receiver = db.relationship('User', primaryjoin='Message.receiver_id == User.user_id', backref='user_messages')
    sender = db.relationship('User', primaryjoin='Message.sender_id == User.user_id', backref='user_messages_0')



t_Persons = db.Table(
    'Persons',
    db.Column('PersonID', db.Integer),
    db.Column('LastName', db.String(255)),
    db.Column('FirstName', db.String(255)),
    db.Column('Address', db.String(255)),
    db.Column('City', db.String(255))
)



class Product(db.Model):
    __tablename__ = 'Product'

    prod_id = db.Column(db.Integer, primary_key=True)
    prod_name = db.Column(db.String(100), nullable=False)
    category_id = db.Column(db.ForeignKey('Category.category_id', ondelete='RESTRICT'), nullable=False, index=True)
    tags = db.Column(db.Text)
    start_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    end_date = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())

    category = db.relationship('Category', primaryjoin='Product.category_id == Category.category_id', backref='products')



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
