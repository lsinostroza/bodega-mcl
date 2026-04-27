from flask import Blueprint, send_file, jsonify
from services.solicitudTraslado_service import get_solicitudes


solicitudtraslado_bp = Blueprint("solicitudtraslado_bp", __name__)

@solicitudtraslado_bp.route("/solicitud-traslados", methods=["GET"])
def listar_solicitudes():
    try:
        solicitudes = get_solicitudes()
        if solicitudes:
            return jsonify(solicitudes)
        else:
            return jsonify({"message": "Solicitudes no encontradas"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


