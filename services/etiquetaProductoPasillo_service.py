from io import BytesIO
from PIL import Image
from pdf417gen import encode, render_image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.graphics.shapes import Drawing

from config.connSQL import get_connectionSQL
from models.etiquetaProductosPasillo_model import EtiquetaProductosPasillo
from utils.logger import configurar_logger

logger = configurar_logger()

def get_etiqueta_producto_pasillo(tipoproducto, almacen, pasillo, cuerpo_ini, cuerpo_fin):

    tipoproducto = tipoproducto.upper()  # Convertir a mayúsculas para la consulta
    almacen = almacen.upper()  # Convertir a mayúsculas para la consulta
    pasillo = pasillo.upper()  # Convertir a mayúsculas para la consulta

    largo_cuerpo_ini = len(str(cuerpo_ini))
    largo_cuerpo_fin = len(str(cuerpo_fin))

    if largo_cuerpo_ini < 2:
        cuerpo_ini = str(cuerpo_ini).zfill(2)  # Rellenar con ceros a la izquierda si es menor a 2 dígitos

    if largo_cuerpo_fin < 2:
        cuerpo_fin = str(cuerpo_fin).zfill(2)  # Rellenar con ceros a la izquierda si es menor a 2 dígitos

    if largo_cuerpo_ini > 5 or largo_cuerpo_fin > 5:
        len_barcode = " and LEN(BARCODE) > 5 "
    else:
        len_barcode = " and LEN(BARCODE) <= 6 "
        
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """
            Select ItemCode, ItemName, TipoProducto, BarCode 
            from sap.dbo.v_UbicacionAlmacen
            Where 
            TipoProducto = ? 
            and Almacen = ? 
            and Pasillo = ? 
            and Cuerpo BETWEEN ? and ? 
            """ + len_barcode + """
            Order by BarCode
        """

        cursor.execute(query, (tipoproducto, almacen, pasillo, cuerpo_ini, cuerpo_fin))
        rows = cursor.fetchall()


        etiquetasPasillo_list = []

        for row in rows:
            etiquetaPasillo = EtiquetaProductosPasillo(*row)
            etiquetasPasillo_list.append(etiquetaPasillo)

        return generate_pdf417_barcode(etiquetasPasillo_list) \
        if etiquetasPasillo_list else None


    except Exception as e:
        logger.error(f"Error al obtener Etiquetas Producto Pasillo: {str(e)}")
        raise Exception(f"Error al obtener Etiquetas Producto Pasillo: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()



def generate_pdf417_barcode(registros, debug=True):
    buffer = BytesIO()

    # Dimensiones fijas de la etiqueta (50mm x 50mm)
    ANCHO_ETIQUETA = 50 * mm
    ALTO_ETIQUETA = 50 * mm

    c = canvas.Canvas(buffer, pagesize=(ANCHO_ETIQUETA, ALTO_ETIQUETA))
    c.setTitle("Etiquetas PDF417")

    # ---------------------------------------------------------
    # DEFINICIÓN DE LAS 3 ZONAS (Coordenadas Y desde abajo hacia arriba)
    # ---------------------------------------------------------
    # ZONA 3 (Inferior): Descripción -> Y: 0mm a 16mm (Alto: 16 mm)
    Z3_Y = 14 * mm
    Z3_ALTO = 5 * mm

    # ZONA 2 (Media): Código de Producto / ItemCode -> Y: 16mm a 28mm (Alto: 12 mm)
    Z2_Y = 20 * mm
    Z2_ALTO = 8 * mm

    # ZONA 1 (Superior): Código de Barras PDF417 -> Y: 28mm a 50mm (Alto: 22 mm)
    Z1_Y = 28 * mm
    Z1_ALTO = 22 * mm

    for row in registros:
        # Dibujar bordes de prueba si debug es True
        if not debug:
            c.setLineWidth(0.5)
            c.setStrokeColorRGB(1, 0, 0)
            c.rect(0, Z1_Y, ANCHO_ETIQUETA, Z1_ALTO)  # Zona 1 (PDF417)
            c.rect(0, Z2_Y, ANCHO_ETIQUETA, Z2_ALTO)  # Zona 2 (ItemCode)
            c.rect(0, Z3_Y, ANCHO_ETIQUETA, Z3_ALTO)  # Zona 3 (Descripción)

        # ---------------------------------------------------------
        # ZONA 1 (Superior): Generación de PDF417 con pdf417gen
        # ---------------------------------------------------------
        tipo_producto = getattr(row, 'TipoProducto', '')
        if tipo_producto == 'HERRAMIENTAS':
            barcode_data = str(getattr(row, 'PDF417', getattr(row, 'ItemCode', ''))).strip().ljust(20, ' ')[:20]
        else:
            barcode_data = str(getattr(row, 'PDF417', getattr(row, 'ItemCode', ''))).strip()

        logger.info(f"Largo PDF417: {len(barcode_data)}")

        if barcode_data:
            # 1. Codificar el texto en la estructura de matriz PDF417
            # Puedes ajustar columns (núm. de columnas) y security_level si requieres más redundancia
            codes = encode(barcode_data, columns=3, security_level=2)

            # 2. Renderizar a imagen PIL en memoria
            # scale: ancho del módulo en px | ratio: proporción de alto/ancho de cada barra
            pil_img = render_image(codes, scale=2, ratio=8, padding=1)

            # 3. Convertir la imagen PIL a un objeto ImageReader de ReportLab
            img_buffer = BytesIO()
            pil_img.save(img_buffer, format='PNG')
            img_buffer.seek(0)
            img_reader = ImageReader(img_buffer)

            # 4. Calcular escalado proporcional para centrar dentro de la Zona 1
            img_w, img_h = pil_img.size
            
            # Reservar un margen máximo dentro de la Zona 1
            max_w = ANCHO_ETIQUETA - (4 * mm)
            max_h = Z1_ALTO - (2 * mm)

            # Mantener la relación de aspecto de la imagen
            scale_factor = min(max_w / img_w, max_h / img_h)
            render_w = img_w * scale_factor
            render_h = img_h * scale_factor

            # Centrar dentro de la Zona 1
            pos_x = (ANCHO_ETIQUETA - render_w) / 2
            pos_y = Z1_Y + (Z1_ALTO - render_h) / 2

            # Dibujar la imagen sobre el canvas
            c.drawImage(img_reader, pos_x, pos_y, width=render_w, height=render_h)

        # ---------------------------------------------------------
        # ZONA 2 (Media): Código de Producto (ItemCode)
        # ---------------------------------------------------------
        style_z2 = ParagraphStyle(
            'Zona2Style',
            fontName='Helvetica-Bold',
            fontSize=18,
            leading=16,
            alignment=TA_CENTER
        )

        item_code = getattr(row, 'ItemCode', '')
        parrafo_z2 = Paragraph(f"<b>{item_code}</b>", style_z2)

        w_z2, h_z2 = parrafo_z2.wrap(ANCHO_ETIQUETA - (4 * mm), Z2_ALTO)
        pos_y_z2 = Z2_Y + (Z2_ALTO - h_z2) / 2
        parrafo_z2.drawOn(c, 2 * mm, pos_y_z2)

        # ---------------------------------------------------------
        # ZONA 3 (Inferior): Descripción
        # ---------------------------------------------------------
        style_z3 = ParagraphStyle(
            'Zona3Style',
            fontName='Helvetica',
            fontSize=8,
            leading=6,
            alignment=TA_CENTER
        )

        descripcion = getattr(row, 'Descripcion', getattr(row, 'ItemName', ''))
        parrafo_z3 = Paragraph(f"{descripcion}", style_z3)

        w_z3, h_z3 = parrafo_z3.wrap(ANCHO_ETIQUETA - (4 * mm), Z3_ALTO)
        pos_y_z3 = Z3_Y + (Z3_ALTO - h_z3) / 2
        parrafo_z3.drawOn(c, 2 * mm, pos_y_z3)


        c.showPage()

    c.save()

    buffer.seek(0)
    
    return buffer

