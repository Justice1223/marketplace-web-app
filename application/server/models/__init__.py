
# Module exports done to provide source file ellision
from flask import Flask
from mysql.connector import OperationalError
from sqlalchemy import text


from .user import User
from .category import Category
from .listing import Listing
from .cred import Cred
from .location import Location
from .message import Message
from .product import Product
from .tokenblocklist import TokenBlocklist
from .database import db

def test_db_connection(main_app: Flask):
    with main_app.app_context():
        try:
            db.session.execute(text("SELECT 1"));
            print("Successfully connected to the database!")
        except Exception as e:
            print("Failed database connection: ")
            print(e)
            exit()

def setup_models(main_app: Flask):
    # engine = create_engine(db_url)
    # Session.configure(bind=engine)
    db.init_app(main_app)

    test_db_connection(main_app)

__all__ = [
    'User',
    'Category',
    'Listing',
    'Cred',
    'Location',
    'Message',
    'Product',
    'setup_models',
    'db'
]
