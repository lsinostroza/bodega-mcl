from flask import Blueprint, request, send_file, jsonify
from services.codigosBarra_service import get_obtener_codigos_barra

codigo_barra_bp = Blueprint("codigo_barra_bp", __name__)

@codigo_barra_bp.route("/codigos-barra/<card_code>", methods=["GET"])
def listar_codigos_barra(card_code):
    try:
        codigos_ean = get_obtener_codigos_barra(card_code)
        return jsonify(codigos_ean)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500



