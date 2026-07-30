from flask import Blueprint, jsonify
from services.obtenerUbicacion_service import get_ubicaciones

ubicaciones_bp = Blueprint('ubicaciones_bp', __name__)

@ubicaciones_bp.route('/ubicaciones/<ubica_code>', methods=['GET'])
def get_ubicaciones_route(ubica_code):
    
    try:
        ubicaciones = get_ubicaciones(ubica_code)
        return jsonify(ubicaciones), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    