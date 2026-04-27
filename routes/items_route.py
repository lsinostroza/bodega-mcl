from flask import Blueprint, jsonify
from services.items_service import get_items

items_bp = Blueprint("items_bp", __name__)

@items_bp.route("/items", methods=["GET"])
def listar_items():
    try:
        items = get_items()
        return jsonify(items)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


