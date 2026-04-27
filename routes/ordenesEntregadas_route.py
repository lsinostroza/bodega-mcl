from flask import Blueprint, jsonify
from services.ordenesEntregadas_service import get_ordenesEntregadas

ordenesEntregadas_bp = Blueprint("ordenesEntregadas_bp", __name__)

@ordenesEntregadas_bp.route("/ordenes-entregadas", methods=["GET"])
def listar_ordenesEntregadas():
    try:
        ordenes = get_ordenesEntregadas()

        if ordenes:
            return jsonify(ordenes)
        else:
            return None
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


