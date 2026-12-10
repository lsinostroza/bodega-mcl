from flask import Blueprint, request, send_file, jsonify
from services.itemDun14_service import get_itemDun14, generar_etiqueta_dun14
#from utils.exportar import exportar_entregas_excel

itemDun14_bp = Blueprint("itemDun14_bp", __name__)

@itemDun14_bp.route("/itemdun14", methods=["GET"])
def listar_dun14():
    try:
        entidad = request.args.get('id', '').strip()
        items = request.args.get('item', '').strip()

        if not entidad or not items:
            return jsonify({"error": "Faltan parámetros 'id' o 'item'"}), 400

        # 'pdf_buffer' ahora contiene directamente el objeto BytesIO devuelto por el servicio
        pdf_buffer = get_itemDun14(entidad, items) 

        if not pdf_buffer:
            return jsonify({"message": f"DUN14 no encontrado para el item: {items}"}), 404

        # Enviamos el buffer directamente
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f"etiqueta_{items}.pdf"
        )
      
    except Exception as e:
        return jsonify({"error": str(e)}), 500

