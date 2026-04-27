from flask import Blueprint, send_file, jsonify
from services.detalleTraslado_service import get_solicitudes


detalletraslado_bp = Blueprint("detalletraslado_bp", __name__)

@detalletraslado_bp.route("/detalle-traslado/<string:docentry>", methods=["GET"])
def listar_solicitudes(docentry):
    try:
        solicitudes = get_solicitudes(docentry)
        if solicitudes:
            return jsonify(solicitudes)
        else:
            return jsonify({"message": "Solicitud no encontrada"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


