
from flask import Blueprint, request, jsonify
from services.revisarPicking_service import validar_revision_items

revisarpicking_bp = Blueprint('revisarpicking_bp', __name__)

@revisarpicking_bp.route('/revisar-picking', methods=['POST'])
def revision_picking():
    try:
        data = request.get_json(silent=True) or {}
        orden = data.get('orden')
        items = data.get('items', [])

        if not orden or not isinstance(items, list) or len(items) == 0:
            return jsonify({"status": "error", "message": "Debe enviar 'orden' y arreglo 'items'."}), 400

        resultados = validar_revision_items(orden, items)
        return jsonify({"status": "success", "orden": orden, "results": resultados}), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
