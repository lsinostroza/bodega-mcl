from flask import Blueprint, send_file, jsonify
from services.entrega_service import get_entrega
from utils.exportar import exportar_entregas_excel

entrega_bp = Blueprint("entrega_bp", __name__)

@entrega_bp.route("/entrega/<string:docnum>", methods=["GET"])
def listar_entrega(docnum):
    try:
        docnum = get_entrega(docnum)
        if docnum:
            return jsonify(docnum)
        else:
            return jsonify({"message": "Entrega no encontrada"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



@entrega_bp.route('/entrega/exportar/<string:docnum>', methods=['GET'])
def exportar_entrega(docnum):
    try:
        data = get_entrega(docnum)
        if not data:
            return jsonify({"message": "No se encontraron entregas"}), 404

        ruta_archivo = exportar_entregas_excel(data)
        return send_file(ruta_archivo, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
