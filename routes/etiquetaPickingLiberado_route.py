from flask import Blueprint, request, send_file, jsonify
# from services.etiquetaPickingLiberado_service import generate_pdf417_barcode
from services.etiquetaPickingLiberado_service import get_pickingReservado_etiquetaPDF, generate_pdf417_barcode

etiquetaPDF_bp = Blueprint("etiquetaPDF_bp", __name__)

@etiquetaPDF_bp.route("/etiquetapdf/<int:picking>", methods=["GET"])
def listar_dun14(picking):
    try:
        # entidad = request.args.get('id', '').strip()
        # items = request.args.get('item', '').strip()

        if not picking:
            return jsonify({"error": "Faltan parámetros 'picking'"}), 400

        # 'pdf_buffer' ahora contiene directamente el objeto BytesIO devuelto por el servicio
        pdf_buffer = get_pickingReservado_etiquetaPDF(picking)

        if not pdf_buffer:
            return jsonify({"message": f"Etiqueta no encontrada para el picking: {picking}"}), 404

        # Enviamos el buffer directamente
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f"picking_{picking}.pdf"
        )
      
    except Exception as e:
        return jsonify({"error": str(e)}), 500

