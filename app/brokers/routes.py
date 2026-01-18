from flask import Blueprint, jsonify

brokers_bp = Blueprint("brokers", __name__)

@brokers_bp.route("/", methods=["GET"])
def get_brokers():
    return jsonify({"message": "Broker list endpoint"})
