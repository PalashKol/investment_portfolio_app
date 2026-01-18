from flask import Blueprint, jsonify

demat_bp = Blueprint("demat_accounts", __name__)

@demat_bp.route("/", methods=["GET"])
def get_demat_accounts():
    return jsonify({"message": "Demat accounts endpoint"})
