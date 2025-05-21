from ..extensions import db
from . import User, Listing, Location

class Message(db.Model):
    __tablename__ = 'Message'

    message_id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, index=True)
    receiver_id = db.Column(db.ForeignKey('User.user_id', ondelete='CASCADE'), nullable=False, index=True)
    listing_id = db.Column(db.ForeignKey('Listing.listing_id', ondelete='CASCADE'), nullable=False, index=True)
    message_text = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, nullable=False, server_default=db.FetchedValue())
    is_read = db.Column(db.Integer, server_default=db.FetchedValue())

    location_id = db.Column(db.ForeignKey('Location.location_id', ondelete='CASCADE'), nullable=False, index=True)

    listing = db.relationship(Listing, foreign_keys=[listing_id], backref='product_listing')
    receiver = db.relationship(User, foreign_keys=[receiver_id], backref='recieved_messages')
    sender = db.relationship(User, foreign_keys=[sender_id], backref='sent_messages')
    location = db.relationship(Location, foreign_keys=[location_id], backref='location')

    def __repr__(self):
        return f"<Message(username:'\{self.message_text}'\)>"
        

    def __str__(self):
        return f"<Message(username:'\{self.message_text}'\)>"
        
