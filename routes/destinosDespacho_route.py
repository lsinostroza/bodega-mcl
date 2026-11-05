from flask import Blueprint, jsonify
from services.destinosDespacho_service import get_destinos_despacho

destinos_despacho_bp = Blueprint('destinos_despacho', __name__) 

@destinos_despacho_bp.route('/destinos-despacho', methods=['GET'])
def destinos_despacho():    
    try:
        destinos = get_destinos_despacho()
        return jsonify(destinos)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
    return jsonify(destinos)    
