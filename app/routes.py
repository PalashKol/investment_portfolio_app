from flask import Blueprint, request, jsonify
from .models import Holding
from . import db

api = Blueprint("api", __name__)

# CREATE
@api.route("/holdings", methods=["POST"])
def create_holding():
    data = request.json
    h = Holding(
        symbol=data["symbol"],
        quantity=data["quantity"],
        avg_price=data["avg_price"],
        exchange=data.get("exchange")
    )
    db.session.add(h)
    db.session.commit()
    return jsonify(h.to_dict()), 201


# READ ALL
@api.route("/holdings", methods=["GET"])
def get_holdings():
    holdings = Holding.query.all()
    return jsonify([h.to_dict() for h in holdings])


# READ ONE
@api.route("/holdings/<int:id>", methods=["GET"])
def get_holding(id):
    h = Holding.query.get_or_404(id)
    return jsonify(h.to_dict())


# UPDATE
@api.route("/holdings/<int:id>", methods=["PUT"])
def update_holding(id):
    h = Holding.query.get_or_404(id)
    data = request.json

    h.symbol = data.get("symbol", h.symbol)
    h.quantity = data.get("quantity", h.quantity)
    h.avg_price = data.get("avg_price", h.avg_price)
    h.exchange = data.get("exchange", h.exchange)

    db.session.commit()
    return jsonify(h.to_dict())


# DELETE
@api.route("/holdings/<int:id>", methods=["DELETE"])
def delete_holding(id):
    h = Holding.query.get_or_404(id)
    db.session.delete(h)
    db.session.commit()
    return jsonify({"message": "Holding deleted"})
