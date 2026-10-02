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
from reportlab.lib.enums import TA_LEFT
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.barcode.eanbc import Ean13BarcodeWidget


logger = configurar_logger()

def get_obtener_codigos_barra(item_code):

    # if not item_code:
    #    return None 

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                Select distinct t0."ItemCode", substring(t0."ItemName",1,25) as "Descripcion", t0."CodeBars" as "CodigoBarra", t1."U_EAN" as "EAN", t1."U_DUN14" as "DUN14", t1."U_UMP" as "UMP", t2."ItmsGrpNam" as "TipoProducto" 
                    , t1."U_SKUClinete" as "SKUCliente", t1."Name" as "Cliente", t1."U_CardCode" as "CardCode"
                    From "CLPRDMAKITA"."OITM" T0
                    LEFT JOIN "CLPRDMAKITA"."@MCL_DUN14" T1 on t1."U_ItemCode"=t0."ItemCode"
                    LEFT JOIN "CLPRDMAKITA"."OITB" T2 on t2."ItmsGrpCod" = t0."ItmsGrpCod"
                    Where t0."ItemCode" = ? 
                    order by 7,1 
                """
        cursor.execute(query, (item_code,))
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



def generate_ean13_barcode(registros):
    buffer = BytesIO()

    ancho_etiqueta = 50 * mm
    alto_etiqueta = 50 * mm

    logger.info(f"registros: {registros}")

    c = canvas.Canvas(buffer, pagesize=(ancho_etiqueta, alto_etiqueta))
    c.setTitle("Etiquetas EAN13")

    for row in registros:
        style1 = ParagraphStyle(
            'Etiqueta1',
            fontName='Helvetica',
            fontSize=9,
            leading=9,
            alignment=TA_CENTER
        )

        # style2 = ParagraphStyle(
        #     'Etiqueta2',
        #     fontName='Helvetica',
        #     fontSize=9,
        #     leading=9,
        #     alignment=TA_LEFT
        # )

        # Asegúrate de que row.ItemCode sea una cadena numérica de 12 o 13 dígitos
        barcode_data = str(row.EAN).strip()

        texto = f"<b>{row.ItemCode}</b>"
        parrafo = Paragraph(texto, style1)

        # Dimensiones y posicionamiento texto superior
        texto_x = 3 * mm
        texto_y = 40 * mm
        texto_height = 5 * mm

        w, h = parrafo.wrap(46 * mm, 16 * mm)
        parrafo.drawOn(
            c,
            texto_x,
            texto_y + (texto_height - h)
        )

        # # Texto del medio (Descripción)
        # texto_x2 = 2 * mm
        # texto_y2 = 18 * mm
        # texto_height2 = 14 * mm

        # texto2 = f"{row.Descripcion}<br/>"
        # parrafo2 = Paragraph(texto2, style2)

        # w, h = parrafo2.wrap(46 * mm, 21 * mm)
        # parrafo2.drawOn(
        #     c,
        #     texto_x2,
        #     texto_y2 + (texto_height2 - h)
        # )

        # Generación e inserción del código de barras EAN13 vectorizado
        # x, y son las coordenadas de origen (esquina inferior izquierda del código)
        barcode_x = 5 * mm
        barcode_y = 5 * mm

        d = Drawing(50, 50)
        # Asegurarse de tener 12 o 13 dígitos (por ejemplo, ajustando con ceros a la izquierda)

        #clean_data = re.sub(r'\D', '', str(row.CodigoBarra))

        #barcode_data = str(row.CodigoBarra).zfill(13)[:13]  # Toma exactamente 12 dígitos
        largo=len(barcode_data)

        if largo > 13:
            codigo = barcode_data[1:13]
        elif largo < 12:
            codigo = "0".join(barcode_data)
        elif largo <= 11:
            codigo = "999999"
        else:
            codigo = barcode_data

        logger.info(f"largo EAN: {largo} | EAN: {codigo}")

        barcode = eanbc.Ean13BarcodeWidget(
            value=str(codigo),
            barHeight=25 * mm,
            barWidth=0.4 * mm,
            humanReadable=True
        )

        d.add(barcode)

        # Renderizar el código de barras vectorial directamente en el canvas
        d.drawOn(c, barcode_x, barcode_y)

        # Nueva página para la siguiente etiqueta
        c.showPage()

    c.save()
    buffer.seek(0)

    return buffer
