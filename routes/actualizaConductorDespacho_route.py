from flask import Blueprint, request, jsonify
from services.actualizaConductorDespacho_service import actualiza_conductor_despacho

actualiza_conductor_despacho_bp = Blueprint('actualiza_conductor_despacho', __name__)

@actualiza_conductor_despacho_bp.route('/cambios-conductor', methods=['PATCH'])
def actualizar_conductor_despacho():

    try:
        data = request.get_json()
        conductor = data.get('Conductor')
        patente = data.get('Patente')
        destino = data.get('Destino')
        zonareparto = data.get('ZonaReparto')

        if not conductor:
            return jsonify({"error": "Faltan parámetros requeridos: Conductor"}), 400

        actualiza_conductor_despacho(conductor, patente, destino, zonareparto)

        return jsonify({"message": "Conductor actualizado correctamente"}), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    