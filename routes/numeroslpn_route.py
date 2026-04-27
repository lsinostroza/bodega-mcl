from flask import Blueprint, send_file, jsonify
from services.numeroslpn_service import get_numeroslpn
from utils.exportar_lpn import exportar_numeroslpn_excel

numeroslpn_bp = Blueprint("numeroslpn_bp", __name__)

@numeroslpn_bp.route("/numlpn/<string:docnum>", methods=["GET"])
def listar_numlpn(docnum):
    try:
        docnum = get_numeroslpn(docnum)
        if docnum:
            return jsonify(docnum)
        else:
            return jsonify({"message": "LPN no encontrados"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



@numeroslpn_bp.route('/numlpn/exportar/<string:docnum>', methods=['GET'])
def exportar_numeroslpn(docnum):
    try:
        data = get_numeroslpn(docnum)
        if not data:
            return jsonify({"message": "No se encontraron Numeros LPN"}), 404

        ruta_archivo = exportar_numeroslpn_excel(data)
        return send_file(ruta_archivo, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

