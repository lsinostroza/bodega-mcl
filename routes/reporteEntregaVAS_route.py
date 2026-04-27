from flask import Blueprint, send_file, jsonify
from services.reporteEntregaVAS_service import get_reporteEntregaVAS
from utils.exportar import exportar_entregas_excel

reporteentrega_bp = Blueprint("reporteentrega_bp", __name__)

@reporteentrega_bp.route("/reporteEntregaVAS", methods=["GET"])
def listar_reporteEntregaVAS():
    try:
        entregasok = get_reporteEntregaVAS()
        if entregasok:
            return jsonify(entregasok)
        else:
            return jsonify({"message": "Entregas OK no encontradas"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

