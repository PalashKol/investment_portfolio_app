from flask import Blueprint, request, jsonify
from app.models import AccountHolder
from app.extensions import db

account_holder_bp = Blueprint("account_holder_bp", __name__)

@account_holder_bp.route("/account-holders", methods=["POST"])
def create_holder():
    data = request.json

    holder = AccountHolder(
        full_name=data["full_name"],
        email=data.get("email"),
        phone=data.get("phone")
    )

    db.session.add(holder)
    db.session.commit()

    return jsonify(holder.to_dict()), 201


@account_holder_bp.route("/account-holders", methods=["GET"])
def list_holders():
    holders = AccountHolder.query.all()
    return jsonify([h.to_dict() for h in holders])


@account_holder_bp.route("/<int:id>", methods=["GET"])
def get_holder(id):
    holder = AccountHolder.query.get_or_404(id)
    return jsonify(holder.to_dict())


@account_holder_bp.route("/<int:id>", methods=["PUT"])
def update_holder(id):
    holder = AccountHolder.query.get_or_404(id)
    data = request.json

    holder.full_name = data.get("full_name", holder.full_name)
    holder.email = data.get("email", holder.email)
    holder.phone = data.get("phone", holder.phone)

    db.session.commit()
    return jsonify(holder.to_dict())


@account_holder_bp.route("/<int:id>", methods=["DELETE"])
def delete_holder(id):
    holder = AccountHolder.query.get_or_404(id)

    db.session.delete(holder)
    db.session.commit()

    return jsonify({"message": "Account holder deleted"})
