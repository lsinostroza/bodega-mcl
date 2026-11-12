from flask import Blueprint, request, jsonify
from services.estatusConductorDespacho_service import actualiza_estatus_conductor_despacho
from utils.logger import configurar_logger

logger = configurar_logger()

actualiza_estatus_conductor_despacho_bp = Blueprint('actualiza_estatus_conductor_despacho', __name__)

@actualiza_estatus_conductor_despacho_bp.route('/estatus-conductor', methods=['PATCH'])
def actualizar_estatus_conductor_despacho():

    try:
        data = request.get_json()
        conductor = data.get('Conductor')
        estatus = data.get('Estatus')

        if not conductor:
            return jsonify({"error": "Faltan parámetros requeridos: Conductor"}), 400

        if estatus == "activar":
            estatus = 'S'
        else:
            estatus = 'N'

        logger.info(f"Actualizando estatus del conductor {conductor} a {estatus}")
        actualiza_estatus_conductor_despacho(conductor, estatus)

        return jsonify({"message": "Conductor actualizado correctamente"}), 200
    
    except Exception as e:
        logger.error(f"Error al actualizar estatus del conductor: {e}")
        return jsonify({"error": str(e)}), 500
    