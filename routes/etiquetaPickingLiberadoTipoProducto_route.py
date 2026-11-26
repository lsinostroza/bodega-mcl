from flask import Blueprint, request, send_file, jsonify
from services.etiquetaPickingLiberadoTipoProducto_service import get_pickingReservado_etiquetaPDF

etiquetaTipoProdPDF_bp = Blueprint("etiquetaTipoProdPDF_bp", __name__)

@etiquetaTipoProdPDF_bp.route("/etiquetaTipoProdPDF/<int:picking>/<string:tipo_prod>", methods=["GET"])
def listar_dun14(picking, tipo_prod):
    try:
        # entidad = request.args.get('id', '').strip()
        # items = request.args.get('item', '').strip()

        if not picking or tipo_prod is None :
            return jsonify({"error": "Faltan parámetros 'picking'"}), 400

        # 'pdf_buffer' ahora contiene directamente el objeto BytesIO devuelto por el servicio
        pdf_buffer = get_pickingReservado_etiquetaPDF(picking, tipo_prod)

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

