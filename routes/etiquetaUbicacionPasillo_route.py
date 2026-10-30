from flask import Blueprint, request, jsonify, send_file, make_response
from services.etiquetaUbicacionPasillo_service import get_etiqueta_ubicacion_pasillo
from utils.logger import configurar_logger
from io import BytesIO

logger = configurar_logger()

etiquetaUbicacionPasillo_bp = Blueprint("etiquetaUbicacionPasillo_bp", __name__)

@etiquetaUbicacionPasillo_bp.route("/etiquetaubicacion/<tipo_producto>", methods=["GET"])
def listar_etiqueta_ubicacion_pasillo(tipo_producto):
    try:
        pasillo = request.args.get('pasillo', '').strip() 
        cuerpo_ini = request.args.get('pini', '').strip() #extrae caracteres del 2 hacia adelante
        cuerpo_fin = request.args.get('pfin', '').strip() #extrae caracteres del 2 hacia adelante
        niveles = request.args.get('niveles', '').strip().split(',')  # recibir niveles separados por coma y convertirlos en lista
        posiciones = request.args.get('posiciones', '').strip()  # Obtener posiciones como cadena

        logger.info(f"Parametros recibidos - Tipo: {tipo_producto.upper()}, Pasillo: {pasillo}, PIni: {cuerpo_ini}, PFin: {cuerpo_fin}, Niveles: {niveles}, Posiciones: {posiciones}")
      
        if not tipo_producto or not cuerpo_ini or not cuerpo_fin or not niveles or not posiciones:
            return jsonify({"error": "Faltan parámetros requeridos"}), 400

      
        """
        Generar el PDF en memoria, debe generar una llamada a la función de servicio para que las etiquetas de ubicacion
         se generen de acuerdo al pasillo, cuerpo, niveles y posiciones seleccionados,
         ejemplo: si el cuerpo_ini es 1 y el cuerpo_fin es 3, los niveles van desde la letra A a la C
         y pueden ser uno o más segun posiciones
        """
        pdf_buffer = get_etiqueta_ubicacion_pasillo(tipo_producto.upper(), pasillo, cuerpo_ini, cuerpo_fin, niveles=niveles, posiciones=posiciones)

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

    

