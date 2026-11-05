from flask import Blueprint, jsonify
from services.repartoDespacho_service import get_zonareparto_despacho

repartos_despacho_bp = Blueprint('repartos_despacho', __name__) 

@repartos_despacho_bp.route('/zona-reparto', methods=['GET'])
def repartos_despacho():    
    try:
        repartos = get_zonareparto_despacho()
        return jsonify(repartos), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
