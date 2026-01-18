from flask import Blueprint, jsonify

reports_bp = Blueprint("reports", __name__)

@reports_bp.route("/summary", methods=["GET"])
def portfolio_summary():
    return jsonify({"message": "Portfolio summary endpoint"})
