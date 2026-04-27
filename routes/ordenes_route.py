from flask import Blueprint, jsonify
from services.ordenes_service import get_ordenes

ordenes_bp = Blueprint("ordenes_bp", __name__)

@ordenes_bp.route("/ordenes", methods=["GET"])
def listar_ordenes():
    try:
        ordenes = get_ordenes()
        return jsonify(ordenes)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


