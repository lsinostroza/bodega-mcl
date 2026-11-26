from flask import Blueprint, request, jsonify
from services.finalizarLPN_service import finalizar_LPN

finalizarLPN_bp = Blueprint('finalizarLPN_bp', __name__)

@finalizarLPN_bp.route('/finalizarLPN/<int:doc_num>', methods=['GET'])
def finalizarLPN_route(doc_num):

    if not doc_num:
        return jsonify({"error": "El número de orden no puede estar vacío."}), 400

    try:
        result = finalizar_LPN(doc_num)
        return jsonify(result)
        
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
        