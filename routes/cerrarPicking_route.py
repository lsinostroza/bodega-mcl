from flask import Blueprint, request, jsonify, send_file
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

        if not result:
            return jsonify({"status": "error", "message": "Error al cerrar el picking."}), 500
        # return jsonify(result), 200 if result.get("status") == "success" else 400

     # Enviamos el buffer directamente
        return send_file(
                result,
                mimetype='application/pdf',
                as_attachment=False,
                download_name=f"picking_{orden}.pdf"
            )

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500