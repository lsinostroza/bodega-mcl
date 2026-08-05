from flask import Blueprint, jsonify
from services.pickingReservado_service import get_pickingReservado  

pickingReservado_bp = Blueprint("pickingReservado_bp", __name__)

@pickingReservado_bp.route("/pickingReservado/<int:numero_orden>", methods=["GET"])
def listar_pickingReservado(numero_orden):

    if not numero_orden:
        return jsonify({"error": "El número de orden no puede estar vacío."}), 400

    try:
        pickingReservado = get_pickingReservado(numero_orden)
        return jsonify(pickingReservado)
        
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    