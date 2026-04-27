from flask import Blueprint, jsonify
from services.detallePicking_service import get_detallePicking

detallepicking_bp = Blueprint("detallepicking_bp", __name__)

# Ruta con parámetro dinámico en la URL
@detallepicking_bp.route("/detallepicking/<string:picking>", methods=["GET"])
def listar_picking(picking):
    try:
        detalle = get_detallePicking(picking)
        if detalle:
            return jsonify(detalle)
        else:
            return jsonify({"message": "Picking No encontrado"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
