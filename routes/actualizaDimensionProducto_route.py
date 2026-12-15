from flask import Blueprint, request, jsonify
from services.logisticaDimension_service import actualiza_dimensiones_producto

actualiza_dimension_producto_bp = Blueprint('actualiza_dimension_producto', __name__)

@actualiza_dimension_producto_bp.route('/actualizar-dimensiones', methods=['PATCH'])
def actualizar_dimension_producto():
    try:
        data = request.get_json()
        itemcode = data.get('itemcode')
        
        # if not itemcode or not imagen_bin or not tipo:
        #     return jsonify({"error": "Faltan parámetros requeridos: itemcode, imagen_bin, tipo"}), 400

        # actualiza_dimensiones_producto(itemcode, imagen_bin, tipo)

        return jsonify({"message": f"Dimensiones del producto {itemcode} actualizadas correctamente"}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

