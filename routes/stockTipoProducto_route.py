from flask import Blueprint, jsonify, request, send_file
from services.stockTipoProducto_service import get_stock_tipo_producto
from utils.exportar_stock_tipoprod import exportar_stock_tipoprod_excel

stockTipoProducto_bp = Blueprint('stockTipoProducto_bp', __name__)  

@stockTipoProducto_bp.route('/stock-tipo-producto', methods=['GET'])
def get_stock_tipo_producto_route():

    try:

        tipo_producto = request.args.get('tipoprod')
        almacen = request.args.get('almacen')

        if not tipo_producto:
            return jsonify({"error": "El parámetro 'tipoprod' es obligatorio."}), 400

        
        stock_items = get_stock_tipo_producto(tipo_producto, almacen)  # Llamada al servicio para obtener los datos
        return jsonify(stock_items), 200

    
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@stockTipoProducto_bp.route('/stock-tipo-producto/export', methods=['GET'])
def exportar_stock_tipoprod_excel_route():

    try:
        tipo_producto = request.args.get('tipoprod')
        almacen = request.args.get('almacen')

        if not tipo_producto:
                return jsonify({"error": "El parámetro 'tipoprod' es obligatorio."}), 400


        data = get_stock_tipo_producto(tipo_producto, almacen)  # Llamada al servicio para obtener los datos
        if not data:
            return jsonify({"message": "No se encontraron registros que exportar"}), 404
     
        ruta_archivo = exportar_stock_tipoprod_excel(data)
        return send_file(ruta_archivo, as_attachment=True)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
