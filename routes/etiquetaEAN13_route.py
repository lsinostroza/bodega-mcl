from flask import Blueprint, request, send_file, jsonify
from services.etiquetaEAN13_service import get_obtener_codigos_barra

etiquetaEAN13_bp = Blueprint("etiquetaEAN13_bp", __name__)

@etiquetaEAN13_bp.route("/etiquetaean13/<item_code>", methods=["GET"])
def listar_etiquetaEAN13(item_code):
    try:
        # entidad = request.args.get('id', '').strip()
        # items = request.args.get('item', '').strip()

        if not item_code:
            return jsonify({"error": "Faltan parámetros Codigo de Barra"}), 400

        # 'pdf_buffer' ahora contiene directamente el objeto BytesIO devuelto por el servicio
        pdf_buffer = get_obtener_codigos_barra(item_code)

        if not pdf_buffer:
            return jsonify({"message": f"Etiqueta no encontrada para el producto: {item_code}"}), 404

        # Enviamos el buffer directamente
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f"etiquetaEAN_{item_code}.pdf"
        )
      
    except Exception as e:
        return jsonify({"error": str(e)}), 500

