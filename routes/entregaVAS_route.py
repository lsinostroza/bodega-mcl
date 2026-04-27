from flask import Blueprint, send_file, jsonify
from services.entregaVAS_service import get_entregaVAS
from utils.exportar import exportar_entregas_excel

entregavas_bp = Blueprint("entregavas_bp", __name__)

@entregavas_bp.route("/entregavas", methods=["GET"])
def listar_entregaVAS():

    try:
        entregas = get_entregaVAS()
        
        if entregas:
            return jsonify(entregas)
        else:
            return jsonify({"message": "Entrega VAS (Y) no encontrada"}), 404
    
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



