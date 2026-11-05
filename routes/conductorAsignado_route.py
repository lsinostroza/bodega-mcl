from flask import Blueprint, jsonify
from services.conductorAsignado_service import get_conductores_asignados

conductor_asignado_bp = Blueprint('conductor_asignado', __name__)

@conductor_asignado_bp.route('/conductores-asignados', methods=['GET'])
def obtener_conductores_asignados():
    try:
        conductores_asignados = get_conductores_asignados()
        return jsonify(conductores_asignados), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
