from flask import Blueprint, jsonify, send_file, request
from services.ubicacionItem_service import get_ubicacion_items
from utils.exportar import exportar_entregas_excel

ubicacionItem_bp = Blueprint('ubicacionItem_bp', __name__)

@ubicacionItem_bp.route('/ubicacion-items/<item_code>', methods=['GET'])
def get_ubicacion_items_route(item_code):
    
    try:
        ubicacion_items = get_ubicacion_items(item_code)
        return jsonify(ubicacion_items)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    


@ubicacionItem_bp.route('/ubicacion-items/export/<item_code>', methods=['GET'])
def exportar_ubicacion_route(item_code):

    try:

        data = get_ubicacion_items(item_code)  # Llamada al servicio para obtener los datos
        if not data:
            return jsonify({"message": "No se encontraron registros que exportar"}), 404
     
        ruta_archivo = exportar_entregas_excel(data)
        return send_file(ruta_archivo, as_attachment=True)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

