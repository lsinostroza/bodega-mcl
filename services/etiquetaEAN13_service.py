import re
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.lib.pagesizes import mm
from reportlab.graphics.barcode import eanbc
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from config.conn import get_connection
from models.codigoBarra_model import CodigoBarra
from utils.logger import configurar_logger
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.graphics.shapes import Drawing
# from reportlab.graphics.barcode.eanbc import Ean13BarcodeWidget
from reportlab.graphics.barcode import createBarcodeDrawing

logger = configurar_logger()

def get_obtener_codigos_barra(item_code, card_code):

    if not item_code or not card_code:
        sql_where = " "
    else:
        sql_where = " and t0.\"ItemCode\" = ? and t1.\"U_CardCode\" = ? "


    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                Select distinct t0."ItemCode", substring(t0."ItemName",1,25) as "Descripcion", t0."CodeBars" as "CodigoBarra" 
                    , t1."U_EAN" as "EAN", t1."U_DUN14" as "DUN14", t1."U_UMP" as "UMP", t2."ItmsGrpNam" as "TipoProducto" 
                    , t1."U_SKUClinete" as "SKUCliente", t1."Name" as "Cliente", t1."U_CardCode" as "CardCode"
                    From "CLPRDMAKITA"."@MCL_DUN14" T1
                    LEFT JOIN "CLPRDMAKITA"."OITM" T0 on t0."ItemCode"=t1."U_ItemCode"
                    LEFT JOIN "CLPRDMAKITA"."OITB" T2 on t2."ItmsGrpCod" = t0."ItmsGrpCod"
                    """ + sql_where + """
                    order by 10,7,1 
                """
        
        cursor.execute(query, (item_code, card_code))
        rows = cursor.fetchall()

        codigosbarra_list = []

        for row in rows:
            codigobarra = CodigoBarra(*row)
            codigosbarra_list.append(codigobarra)

        return generate_ean13_barcode(codigosbarra_list) \
        if codigosbarra_list else None


    except Exception as e:
        logger.error(f"Error al obtener Codigo de barra: {str(e)}")
        raise Exception(f"Error al obtener Codigo de barra: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()



def generate_ean13_barcode(registros, debug=False):
    """
    Genera un PDF con etiquetas EAN-13 de 50mm x 50mm divididas en 3 zonas.
    :param registros: Lista de objetos/filas con datos del artículo.
    :param debug: Si es True, dibuja líneas rojas delimitando las 3 zonas para pruebas.
    """
    buffer = BytesIO()

    # Dimensiones fijas de la etiqueta
    ANCHO_ETIQUETA = 50 * mm
    ALTO_ETIQUETA = 50 * mm

    c = canvas.Canvas(buffer, pagesize=(ANCHO_ETIQUETA, ALTO_ETIQUETA))
    c.setTitle("Etiquetas EAN13")

    # ---------------------------------------------------------
    # DEFINICIÓN DE LAS 3 ZONAS (Coordenadas Y desde abajo hacia arriba)
    # Total de alto = 50 mm
    # ---------------------------------------------------------
    # ZONA 1 (Superior): Nombre / ItemCode -> Alto: 10 mm (40mm a 50mm)
    Z1_Y = 40 * mm
    Z1_ALTO = 10 * mm

    # ZONA 2 (Central): Código de Barras EAN13 -> Alto: 28 mm (12mm a 40mm)
    Z2_Y = 12 * mm
    Z2_ALTO = 28 * mm

    # ZONA 3 (Inferior): Descripción / Texto -> Alto: 12 mm (0mm a 12mm)
    Z3_Y = 0 * mm
    Z3_ALTO = 12 * mm

    for row in registros:
        # Dibujar bordes de diagnóstico/prueba si debug es True
        if debug:
            c.setLineWidth(0.5)
            c.setStrokeColorRGB(1, 0, 0)  # Borde rojo delimitando las zonas
            c.rect(0, Z1_Y, ANCHO_ETIQUETA, Z1_ALTO)  # Zona 1
            c.rect(0, Z2_Y, ANCHO_ETIQUETA, Z2_ALTO)  # Zona 2
            c.rect(0, Z3_Y, ANCHO_ETIQUETA, Z3_ALTO)  # Zona 3

        # ---------------------------------------------------------
        # ZONA 1: Nombre / Código de Artículo (Superior)
        # ---------------------------------------------------------
        style_z1 = ParagraphStyle(
            'Zona1Style',
            fontName='Helvetica-Bold',
            fontSize=12,
            leading=10,
            alignment=TA_CENTER
        )
        item_code = getattr(row, 'ItemCode', '')
        parrafo_z1 = Paragraph(f"<b>{item_code}</b>", style_z1)

        w_z1, h_z1 = parrafo_z1.wrap(ANCHO_ETIQUETA - (4 * mm), Z1_ALTO)
        pos_y_z1 = Z1_Y + (Z1_ALTO - h_z1) / 2
        parrafo_z1.drawOn(c, 2 * mm, pos_y_z1)

        # ---------------------------------------------------------
        # ZONA 2: Código de Barras EAN-13 (Central)
        # ---------------------------------------------------------
        barcode_data = str(getattr(row, 'EAN', '')).strip()
        largo = len(barcode_data)

        # Validación estricta por longitud original
        if largo > 13:
            codigo = barcode_data[1:13]
        elif largo < 12:
            codigo = "0".join(barcode_data)
        elif largo <= 11:
            codigo = "999999999999"  # Ajustado a 12/13 caracteres para evitar crash de ReportLab
        elif largo==13:
            codigo = barcode_data

        logger.info(f"Largo EAN: {largo} | EAN procesado: {codigo}")

        d = Drawing(ANCHO_ETIQUETA, Z2_ALTO)

      
        # 2. Crear el código de barras EAN13 como un "Drawing" de ReportLab
        # Nota: EAN-13 requiere exactamente 12 o 13 dígitos numéricos.
        # Si pasas 12, ReportLab calculará el dígito de control automáticamente.
        barcode = createBarcodeDrawing('EAN13', value=codigo, width=150, height=80)
        
        # 3. Dibujar el código de barras en coordenadas específicas (x, y)
        # Las coordenadas empiezan desde la esquina inferior izquierda (0,0)
        # barcode.drawOn(c, 100, 600)
        
        # Añadir un texto decorativo opcional
        # c.drawString(100, 690, "Código de Barras de Producto (EAN-13):")

        # barcode = eanbc.Ean13BarcodeWidget(
        #     value=codigo,
        #     barHeight=22 * mm,   # Alto de las barras verticales
        #     barWidth=0.40 * mm,  # Ancho de las barras (se adapta bien a ~38mm)
        #     humanReadable=True,
        #     fontSize=10
        # )

        # Centrar horizontalmente el código de barras en la Zona 2
        bounds = barcode.getBounds()
        ancho_bc = bounds[2] - bounds[0]
        bc_x = (ANCHO_ETIQUETA - ancho_bc) / 2

        d.add(barcode)
        d.drawOn(c, bc_x, Z2_Y + (Z2_ALTO - 22 * mm) / 2)

        # ---------------------------------------------------------
        # ZONA 3: Descripción (Inferior)
        # ---------------------------------------------------------
        style_z3 = ParagraphStyle(
            'Zona3Style',
            fontName='Helvetica',
            fontSize=10,
            leading=11,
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


#entrega 1
#import logging
#from io import BytesIO
#from reportlab.lib.units import mm
#from reportlab.pdfgen import canvas
#from reportlab.platypus import Paragraph
#from reportlab.lib.styles import ParagraphStyle
#from reportlab.lib.enums import TA_CENTER
#from reportlab.graphics.shapes import Drawing
#from reportlab.graphics.barcode import eanbc
#
#logger = logging.getLogger(__name__)
#
#def generate_ean13_barcode(registros, debug=False):
#    buffer = BytesIO()
#
#    # Dimensiones globales de la etiqueta (50mm x 50mm)
#    ANCHO_ETIQUETA = 50 * mm
#    ALTO_ETIQUETA = 50 * mm
#
#    c = canvas.Canvas(buffer, pagesize=(ANCHO_ETIQUETA, ALTO_ETIQUETA))
#    c.setTitle("Etiquetas EAN13")
#
#    # ---------------------------------------------------------
#    # DEFINICIÓN DE LAS 3 ZONAS (Coordenadas Y desde abajo hacia arriba)
#    # Total de alto = 50 mm
#    # ---------------------------------------------------------
#    # ZONA 1 (Superior): Nombre / ItemCode -> Alto: 12 mm
#    Z1_Y = 38 * mm
#    Z1_ALTO = 12 * mm
#
#    # ZONA 2 (Central): Código de Barras EAN13 -> Alto: 26 mm
#    Z2_Y = 12 * mm
#    Z2_ALTO = 26 * mm
#
#    # ZONA 3 (Inferior): Descripción / Texto -> Alto: 12 mm
#    Z3_Y = 0 * mm
#    Z3_ALTO = 12 * mm
#
#    for row in registros:
#        # Dibujar bordes de diagnóstico si debug es True
#        if debug:
#            c.setLineWidth(0.5)
#            c.setStrokeColorRGB(1, 0, 0)  # Borde rojo
#            # Zona 1
#            c.rect(0, Z1_Y, ANCHO_ETIQUETA, Z1_ALTO)
#            # Zona 2
#            c.rect(0, Z2_Y, ANCHO_ETIQUETA, Z2_ALTO)
#            # Zona 3
#            c.rect(0, Z3_Y, ANCHO_ETIQUETA, Z3_ALTO)
#
#        # ---------------------------------------------------------
#        # ZONA 1: Nombre / Código de Artículo (Superior)
#        # ---------------------------------------------------------
#        style_z1 = ParagraphStyle(
#            'Zona1Style',
#            fontName='Helvetica-Bold',
#            fontSize=8,
#            leading=10,
#            alignment=TA_CENTER
#        )
#        texto_z1 = f"<b>{getattr(row, 'ItemCode', '')}</b>"
#        parrafo_z1 = Paragraph(texto_z1, style_z1)
#        
#        w_z1, h_z1 = parrafo_z1.wrap(ANCHO_ETIQUETA - (4 * mm), Z1_ALTO)
#        # Centrado vertical dentro de la Zona 1
#        pos_y_z1 = Z1_Y + (Z1_ALTO - h_z1) / 2
#        parrafo_z1.drawOn(c, 2 * mm, pos_y_z1)
#
#        # ---------------------------------------------------------
#        # ZONA 2: Código de Barras EAN-13 (Central)
#        # ---------------------------------------------------------
#        barcode_raw = str(getattr(row, 'EAN', '')).strip()
#        
#        # Saneamiento del código EAN (EAN13 requiere 12 o 13 dígitos)
#        codigo_numerico = ''.join(filter(str.isdigit, barcode_raw))
#        if len(codigo_numerico) >= 12:
#            codigo = codigo_numerico[:12]  # Tomar 12 dígitos, ReportLab calcula el dígito verificador 13
#        else:
#            codigo = codigo_numerico.zfill(12)
#
#        d = Drawing(ANCHO_ETIQUETA, Z2_ALTO)
#        barcode = eanbc.Ean13BarcodeWidget(
#            value=codigo,
#            barHeight=16 * mm,   # Alto de las barras
#            barWidth=0.33 * mm,  # Ancho de cada módulo (0.33mm ajusta bien a ~38mm total de ancho)
#            humanReadable=True,
#            fontSize=7
#        )
#
#        # Centrar el widget dentro de la Zona 2
#        bounds = barcode.getBounds()
#        ancho_bc = bounds[2] - bounds[0]
#        bc_x = (ANCHO_ETIQUETA - ancho_bc) / 2
#        
#        d.add(barcode)
#        d.drawOn(c, bc_x, Z2_Y + 2 * mm)
#
#        # ---------------------------------------------------------
#        # ZONA 3: Descripción (Inferior)
#        # ---------------------------------------------------------
#        style_z3 = ParagraphStyle(
#            'Zona3Style',
#            fontName='Helvetica',
#            fontSize=7,
#            leading=8,
#            alignment=TA_CENTER
#        )
#        descripcion = getattr(row, 'Descripcion', getattr(row, 'ItemName', ''))
#        parrafo_z3 = Paragraph(f"{descripcion}", style_z3)
#
#        w_z3, h_z3 = parrafo_z3.wrap(ANCHO_ETIQUETA - (4 * mm), Z3_ALTO)
#        # Centrado vertical dentro de la Zona 3
#        pos_y_z3 = Z3_Y + (Z3_ALTO - h_z3) / 2
#        parrafo_z3.drawOn(c, 2 * mm, pos_y_z3)
#
#        # Finalizar página actual
#        c.showPage()
#
#    c.save()
#    buffer.seek(0)
#    return buffer


#original
#def generate_ean13_barcode(registros):
#    buffer = BytesIO()
#
#    ancho_etiqueta = 50 * mm
#    alto_etiqueta = 50 * mm
#
#    logger.info(f"registros: {registros}")
#
#    c = canvas.Canvas(buffer, pagesize=(ancho_etiqueta, alto_etiqueta))
#    c.setTitle("Etiquetas EAN13")
#
#    for row in registros:
#        style1 = ParagraphStyle(
#            'Etiqueta1',
#            fontName='Helvetica',
#            fontSize=9,
#            leading=9,
#            alignment=TA_CENTER
#        )
#
#        barcode_data = str(row.EAN).strip()
#
#        texto = f"<b>{row.ItemCode}</b>"
#        parrafo = Paragraph(texto, style1)
#
#        # Dimensiones y posicionamiento texto superior
#        texto_x = 3 * mm
#        texto_y = 40 * mm
#        texto_height = 5 * mm
#
#        w, h = parrafo.wrap(46 * mm, 16 * mm)
#        parrafo.drawOn(
#            c,
#            texto_x,
#            texto_y + (texto_height - h)
#        )
#
#
#        # Generación e inserción del código de barras EAN13 vectorizado
#        # x, y son las coordenadas de origen (esquina inferior izquierda del código)
#        barcode_x = 5 * mm
#        barcode_y = 5 * mm
#
#        d = Drawing(50, 50)
#        # Asegurarse de tener 12 o 13 dígitos (por ejemplo, ajustando con ceros a la izquierda)
#        #clean_data = re.sub(r'\D', '', str(row.CodigoBarra))
#        #barcode_data = str(row.CodigoBarra).zfill(13)[:13]  # Toma exactamente 12 dígitos
#
#        largo=len(barcode_data)
#
#        if largo > 13:
#            codigo = barcode_data[1:13]
#        elif largo < 12:
#            codigo = "0".join(barcode_data)
#        elif largo <= 11:
#            codigo = "999999"
#        else:
#            codigo = barcode_data
#
#        logger.info(f"largo EAN: {len(barcode_data)} | EAN: {codigo}")
#
#        barcode = eanbc.Ean13BarcodeWidget(
#            value=str(codigo),
#            barHeight=25 * mm,
#            barWidth=0.4 * mm,
#            humanReadable=True
#        )
#
#        d.add(barcode)
#
#        # Renderizar el código de barras vectorial directamente en el canvas
#        d.drawOn(c, barcode_x, barcode_y)
#
#        # Nueva página para la siguiente etiqueta
#        c.showPage()
#
#    c.save()
#    buffer.seek(0)
#
#    return buffer
#