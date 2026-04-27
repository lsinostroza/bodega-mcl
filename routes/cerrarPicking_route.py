from flask import Blueprint, request, jsonify
from services.cerrarPicking_service import cerrar_picking

cerrarPicking_bp = Blueprint('cerrarPicking_bp', __name__)

@cerrarPicking_bp.route('/cerrar-picking', methods=['POST'])

def cerrar_picking_route():
    try:
        data = request.get_json(silent=True) or {}
        orden   = str(data.get('orden', '')).strip()
        embalaje = data.get('embalaje', {})
        items    = data.get('items', [])  # [{ itemcode, tope, revisado }]

        if not orden or not isinstance(embalaje, dict) or not isinstance(items, list) or not items:
            return jsonify({"status": "error", "message": "Datos de cierre incompletos."}), 400

        result = cerrar_picking(orden, embalaje, items)
        return jsonify(result), 200 if result.get("status") == "success" else 400

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500