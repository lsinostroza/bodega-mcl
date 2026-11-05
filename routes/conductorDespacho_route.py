from flask import Blueprint, jsonify
from services.conductorDespacho_service import get_conductor_despacho

conductor_despacho_bp = Blueprint("conductor_despacho_bp", __name__)

# Ruta para obtener todos los conductores de despacho
@conductor_despacho_bp.route("/conductor-despacho", methods=["GET"])
def obtener_conductores_despacho():

    try:
        conductores = get_conductor_despacho()
        if conductores:
            return jsonify(conductores)
        else:
            return jsonify({"message": "No se encontraron conductores de despacho"}), 404
        
    except Exception as e:
        return jsonify({"message": f"Error al obtener los conductores de despacho: {str(e)}"}), 500
