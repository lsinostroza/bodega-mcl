from config.conn import get_connection
from models.dun14_model import Dun14
from utils.logger import configurar_logger
from io import BytesIO
import base64
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.graphics.barcode import createBarcodeDrawing
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF

logger = configurar_logger()

def get_itemDun14(entidad, item):
    logger.info(f"Consultando entidad: {entidad} e Item: {item}")

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ 
            Select d."U_CardCode", d."Name", d."U_ItemCode", i."ItemName",
            d."U_SKUClinete", d."U_EAN", d."U_DUN14", d."U_UMP"
            from "CLPRDMAKITA"."@MCL_DUN14" d 
            LEFT JOIN "CLPRDMAKITA"."OITM" i on i."ItemCode" = d."U_ItemCode" 
            Where d."U_CardCode" = ? and d."U_ItemCode" = ? 
        """

        cursor.execute(query, (entidad, item))
        row = cursor.fetchone() # Usamos fetchone porque solo necesitamos una etiqueta

        if row:
            item_code = row[2]
            cod_dun14 = row[6]
            cant_ump = row[7]
            
            # Devolvemos el PDF generado (el buffer de BytesIO) directamente
            return generar_etiqueta_dun14(item_code, cod_dun14, cant_ump)
        
        return None # Si no hay datos

    except Exception as e:
        raise Exception(f"Error en BD: {str(e)}")
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


def generar_etiqueta_dun14(item_code, cod_dun14, cant_ump):
    buffer = BytesIO()
    # Tamaño 100mm x 50mm
    ancho_etiqueta = 100 * mm
    alto_etiqueta = 50 * mm
    
    c = canvas.Canvas(buffer, pagesize=(ancho_etiqueta, alto_etiqueta))
    
    # --- ESTO CAMBIA EL NOMBRE DE LA PESTAÑA ---
    c.setTitle(f"Etiqueta - {item_code}")
    
    # --- CABECERA (Item Code) ---
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(ancho_etiqueta / 2, 42 * mm, item_code)
    
    # --- CÓDIGO DE BARRAS (CODE128) ---
    # Aumentamos barWidth a 0.6mm para que ocupe más ancho
    # barHeight a 20mm para que sea muy fácil de escanear
    barcode = createBarcodeDrawing('Code128', 
                                   value=cod_dun14, 
                                   barWidth=0.8 * mm, 
                                   barHeight=28 * mm, 
                                   humanReadable=True,
                                   fontSize=12)
    
    # Calculamos la posición X para que el código quede centrado
    # barcode.width nos da el ancho total calculado del dibujo
    x_pos = (ancho_etiqueta - barcode.width) / 2
    
    # Dibujamos el código de barras centrado
    renderPDF.draw(barcode, c, x_pos, 9 * mm)
    
    # --- PIE (Cantidad) ---
    c.setFont("Helvetica-Bold", 12)
    c.setFillColorRGB(0, 0, 0)
    # Dibujamos "Qty" un poco más grande y centrado
    c.drawCentredString(ancho_etiqueta / 2, 5 * mm, f"Qty: {cant_ump}")

    c.showPage()
    c.save()

    buffer.seek(0)
    return buffer