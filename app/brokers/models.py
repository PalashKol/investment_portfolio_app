from app.extensions import db

class Broker(db.Model):
    __tablename__ = "brokers"

    broker_id = db.Column(db.Integer, primary_key=True)
    broker_name = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(50))
    website = db.Column(db.String(255))
