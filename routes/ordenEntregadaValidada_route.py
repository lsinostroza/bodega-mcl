from flask import Blueprint, send_file, jsonify
from services.ordenEntregadaValidada_service import get_ordenEntregadaValidada


ordenEntregadaValidada_bp = Blueprint("ordenEntregadaValidada_bp", __name__)

@ordenEntregadaValidada_bp.route("/orden-entregadaval/<string:docnum>", methods=["GET"])
def listar_ordenentregadavalidada(docnum):
    try:
        ordenentregada = get_ordenEntregadaValidada(docnum)
        
        if ordenentregada:
            return jsonify(ordenentregada)
        else:
            return jsonify({"message": "Orden Entregada no encontrada"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


