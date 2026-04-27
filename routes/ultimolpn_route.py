from flask import Blueprint, send_file, jsonify
from services.ultimolpn_service import get_ultimolpn


ultimolpn_bp = Blueprint("ultimolpn_bp", __name__)

@ultimolpn_bp.route("/numlpn/ultimo", methods=["GET"])
def listar_ultimonumlpn():
    try:
        ultimo = get_ultimolpn()
        if ultimo:
            return jsonify(ultimo)
        else:
            return jsonify({"message": "Ultimo LPN no encontrado"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

