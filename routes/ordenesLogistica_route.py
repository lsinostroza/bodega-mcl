from flask import Blueprint, jsonify
from services.ordenesLogistica_service import get_ordenesLogistica

ordenLogistica_bp = Blueprint("ordenlogistica_bp", __name__)

@ordenLogistica_bp.route("/ordenlogistica", methods=["GET"])
def listar_ordenes():
    try:
        ordenes = get_ordenesLogistica()
        return jsonify(ordenes)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


