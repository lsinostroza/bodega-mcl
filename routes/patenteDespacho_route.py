from flask import Blueprint, jsonify
from services.patenteDespacho_service import get_patente_despacho

patente_despacho_bp = Blueprint("patente_despacho_bp", __name__)

# Ruta para obtener todas las patentes de despacho
@patente_despacho_bp.route("/patente-despacho", methods=["GET"])
def obtener_patentes_despacho():

    try:
        patentes = get_patente_despacho()
        if patentes:
            return jsonify(patentes), 200
        else:
            return jsonify({"message": "No se encontraron patentes de despacho"}), 404
        
    except Exception as e:
        return jsonify({"message": f"Error al obtener las patentes de despacho: {str(e)}"}), 500
