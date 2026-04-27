from flask import Blueprint, send_file, jsonify
from services.entradaMercancia_service import get_entradaMercancia
from utils.exportar import exportar_entregas_excel

entrada_bp = Blueprint("entrada_bp", __name__)

@entrada_bp.route("/entradaMerc/<string:docnum>", methods=["GET"])
def listar_entrada(docnum):
    try:
        docnum = get_entradaMercancia(docnum)
        if docnum:
            return jsonify(docnum)
        else:
            return jsonify({"message": "Entrada no encontrada"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



