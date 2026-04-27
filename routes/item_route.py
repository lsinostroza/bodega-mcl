from flask import Blueprint, jsonify
from services.item_service import get_itemcode

item_bp = Blueprint("item_bp", __name__)

@item_bp.route("/item/<string:itemcode>", methods=["GET"])
def listar_item(itemcode):
    try:
        item = get_itemcode(itemcode)
        if item:
            return jsonify(item)
        else:
            return jsonify({"message": "Item no encontrado"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
