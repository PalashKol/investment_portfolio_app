from . import db
class AccountHolder(db.Model):
    __tablename__ = "account_holders"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(20))

    demat_accounts = db.relationship("DematAccount", backref="account_holder", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "phone": self.phone
        }

class DematAccount(db.Model):
    __tablename__ = "demat_accounts"

    id = db.Column(db.Integer, primary_key=True)
    broker_name = db.Column(db.String(50), nullable=False)
    account_number = db.Column(db.String(50), unique=True, nullable=False)

    account_holder_id = db.Column(
        db.Integer,
        db.ForeignKey("account_holders.id"),
        nullable=False
    )

    holdings = db.relationship("Holding", backref="demat_account", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "broker_name": self.broker_name,
            "account_number": self.account_number,
            "account_holder_id": self.account_holder_id
        }

class Holding(db.Model):
    __tablename__ = "holdings"

    id = db.Column(db.Integer, primary_key=True)

    demat_account_id = db.Column(
        db.Integer,
        db.ForeignKey("demat_accounts.id"),
        nullable=False
    )

    symbol = db.Column(db.String(20), nullable=False)
    quantity = db.Column(db.Float, nullable=False)
    avg_price = db.Column(db.Float, nullable=False)
    exchange = db.Column(db.String(20))

    def to_dict(self):
        return {
            "id": self.id,
            "demat_account_id": self.demat_account_id,
            "symbol": self.symbol,
            "quantity": self.quantity,
            "avg_price": self.avg_price,
            "exchange": self.exchange
        }

