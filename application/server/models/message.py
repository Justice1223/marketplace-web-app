from ..extensions import db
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

    listing = db.relationship('Listing', primaryjoin='Message.listing_id == Listing.listing_id', backref='messages')
    receiver = db.relationship('User', primaryjoin='Message.receiver_id == User.user_id', backref='user_messages')
    sender = db.relationship('User', primaryjoin='Message.sender_id == User.user_id', backref='user_messages_0')
    location = db.relationship('Location', primaryjoin='Message.location_id == Location.location_id', backref='user_messages_1')

    def __repr__(self):
        return f"<Message(username:'\{self.message_text}'\)>"
        

    def __str__(self):
        return f"<Message(username:'\{self.message_text}'\)>"
        
