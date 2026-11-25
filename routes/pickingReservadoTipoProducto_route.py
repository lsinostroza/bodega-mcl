from flask import Blueprint, jsonify
from services.pickingReservado_service import get_pickingReservado_tipoproducto  

pickingReservadoTipo_bp = Blueprint("pickingReservadoTipo_bp", __name__)

@pickingReservadoTipo_bp.route("/pickingReservadoTipo/<int:numero_orden>/<string:tipo_producto>", methods=["GET"])
def listar_pickingReservado(numero_orden, tipo_producto):

    if not numero_orden:
        return jsonify({"error": "El número de orden no puede estar vacío."}), 400

    try:
        pickingReservado = get_pickingReservado_tipoproducto(numero_orden, tipo_producto)
        return jsonify(pickingReservado)
        
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    