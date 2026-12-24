import base64
from io import BytesIO

from flask import Blueprint, make_response, request, jsonify, send_file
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

        #recibimos las respueta de la etiqueta en base64 y la enviamos como archivo PDF
        etiqueta_b64 = result
        etiqueta_bytes = BytesIO(base64.b64decode(etiqueta_b64))

        #enviamos el archivo PDF como respuesta para que el cliente pueda descargarlo y el status de la respuesta sea 200 si todo fue correcto
        # Si algo sale mal, devuelves 400 en JSON
        if not etiqueta_bytes:
            return jsonify({"error": "No se pudo generar la etiqueta"}), 400

        # Crear la respuesta explícitamente con status 200
        response = make_response(send_file(
            etiqueta_bytes,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f"picking_{orden}.pdf"
        ))
        response.status_code = 200

        #return response
        return jsonify( response, {"status": "success", "message": "Picking cerrado y etiqueta generada correctamente."}), 200
    

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500