from flask import Blueprint, send_file, jsonify
from services.obtenerEntregaOV_service import get_obtener_entregaov

obtenerentregaov_bp = Blueprint("obtenerentregaov_bp", __name__)

@obtenerentregaov_bp.route("/obtener-entregaov/<string:docnum>", methods=["GET"])
def listar_entregaov(docnum):
    try:
        docnum = get_obtener_entregaov(docnum)
        if docnum:
            return jsonify(docnum)
        else:
            return jsonify({"message": "Entrega no encontrada"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

