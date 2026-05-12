from flask import Blueprint, send_file, jsonify
from services.dun14_service import get_dun14
#from utils.exportar import exportar_entregas_excel

dun14_bp = Blueprint("dun14_bp", __name__)

@dun14_bp.route("/dun14/<string:entidad>", methods=["GET"])
def listar_dun14(entidad):
    try:
        dun14 = get_dun14(entidad)
        if dun14:
            return jsonify(dun14)
        else:
            return jsonify({"message": "DUN14 no encontrados"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



# @entrega_bp.route('/entrega/exportar/<string:docnum>', methods=['GET'])
# def exportar_entrega(docnum):
#     try:
#         data = get_entrega(docnum)
#         if not data:
#             return jsonify({"message": "No se encontraron entregas"}), 404

#         ruta_archivo = exportar_entregas_excel(data)
#         return send_file(ruta_archivo, as_attachment=True)

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
