from flask import Blueprint, jsonify
from services.ubicacionItem_service import get_ubicacion_items

ubicacionItem_bp = Blueprint('ubicacionItem_bp', __name__)

@ubicacionItem_bp.route('/ubicacion-items/<item_code>', methods=['GET'])
def get_ubicacion_items_route(item_code):
    
    try:
        ubicacion_items = get_ubicacion_items(item_code)
        return jsonify(ubicacion_items)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    