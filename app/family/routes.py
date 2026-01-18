from flask import Blueprint, jsonify

family_bp = Blueprint("family", __name__)

@family_bp.route("/", methods=["GET"])
def get_family():
    return jsonify({"message": "Family members endpoint"})
