from flask import Blueprint, request, jsonify, send_file, make_response
from services.etiquetaProductoPasillo_service import get_etiqueta_producto_pasillo
from utils.logger import configurar_logger
from io import BytesIO

logger = configurar_logger()

etiquetaProductoPasillo_bp = Blueprint("etiquetaProductoPasillo_bp", __name__)

@etiquetaProductoPasillo_bp.route("/etiquetaproductopasillo/<tipo_producto>", methods=["GET"])
def listar_etiqueta_producto_pasillo(tipo_producto):
    try:
        almacen = request.args.get('almacen', '').strip()
        cuerpo_ini = request.args.get('pini', '').strip()[1:3] #extrae caracteres del 2 hacia adelante
        cuerpo_fin = request.args.get('pfin', '').strip()[1:3] #extrae caracteres del 2 hacia adelante

        if not tipo_producto or not almacen or not cuerpo_ini or not cuerpo_fin:
            return jsonify({"error": "Faltan parámetros requeridos"}), 400

        pasillo = request.args.get('pini', '').strip()[:1] #estrae el primer caracter del parametro pini para obtener el pasillo
        

        logger.info(f"Parametros recibidos - Tipo: {tipo_producto.upper()}, Almacen: {almacen}, Pasillo: {pasillo}, PIni: {cuerpo_ini}, PFin: {cuerpo_fin}")

        # Generar el PDF en memoria
        pdf_buffer = get_etiqueta_producto_pasillo(tipo_producto.upper(), almacen, pasillo, cuerpo_ini, cuerpo_fin)

        if not pdf_buffer:
            return jsonify({"message": f"Etiqueta no encontrada para los productos: {tipo_producto} del pasillo: {pasillo}"}), 404

        # ---------------------------------------------------------
        # CONTROL DE MEMORIA Y COMPATIBILIDAD CON NAVEGADORES
        # ---------------------------------------------------------
        # 1. Asegurar la posición 0 del buffer y obtener su tamaño
        pdf_buffer.seek(0, 2)
        pdf_size = pdf_buffer.tell()
        pdf_buffer.seek(0)

        # 2. Determinar el nombre del archivo
        filename = f"etiquetaPDF_{tipo_producto.upper()}.pdf"

        # 3. Enviar archivo usando send_file
        response = make_response(
            send_file(
                pdf_buffer,
                mimetype='application/pdf',
                as_attachment=False,  # 'inline' para visualización
                download_name=filename
            )
        )

        # 4. Configurar cabeceras explícitas para evitar fallos de renderizado en visores del navegador
        response.headers['Content-Length'] = pdf_size
        response.headers['Content-Disposition'] = f'inline; filename="{filename}"'
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '0'

        return response

    except Exception as e:
        logger.error(f"Error generando etiquetas PDF: {str(e)}", exc_info=True)
        return jsonify({"error": "Error interno al generar las etiquetas PDF"}), 500

    

