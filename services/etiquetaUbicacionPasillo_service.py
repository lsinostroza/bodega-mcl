from io import BytesIO
from PIL import Image
from pdf417gen import encode, render_image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib import colors
from reportlab.graphics.shapes import Drawing, Polygon

from config.connSQL import get_connectionSQL
from models.etiquetaUbicacionPasillo_model import EtiquetaUbicacionPasillo
from utils.logger import configurar_logger

logger = configurar_logger()

def get_etiqueta_ubicacion_pasillo(tipoproducto, pasillo, cuerpo_ini, cuerpo_fin, niveles, posiciones):

    tipoproducto = tipoproducto.upper()  # Convertir a mayúsculas para la consulta
    pasillo = pasillo.upper()  # Convertir a mayúsculas para la consulta
    """
    los niveles se reciben como lista, por ejemplo: ['A', 'B', 'C'] y se deben procesar en el ciclo para generar las etiquetas
    por separado cada pasillo, cada cuerpo y cada nivel, y cada posición, por ejemplo: 
    si el cuerpo_ini es 1 y el cuerpo_fin es 3, los niveles van desde la letra A a la C  y pueden ser uno o más segun posiciones
    las etiquetas se deben generar para:
    PASILLO A, Cuerpo 1, Nivel A, Posición 1
    PASILLO A, Cuerpo 1, Nivel A, Posición 2...
    finalizado sigue con el siguiente nivel y así sucesivamente hasta llegar al cuerpo final, luego avanzar al siguiente nivel y así sucesivamente.
    Ningun etqueta debe tener el mismo codigo de barra ni los niveles agrupados en la descripcion   
    """

    niveles = [nivel.strip().upper() for nivel in niveles if nivel.strip()]  # Limpiar y convertir a mayúsculas

    #validar integer de los cuerpos y posiciones
    cuerpo_val_ini = int(cuerpo_ini) if cuerpo_ini.isdigit() else 0
    cuerpo_val_fin = int(cuerpo_fin) if cuerpo_fin.isdigit() else 0
    posiciones_val = int(posiciones) if posiciones.isdigit() else 0


    try:
        
        etiquetasPasillo_list = []

        # Ciclo para generar las etiquetas según los parámetros recibidos
        for cuerpo in range(cuerpo_val_ini, cuerpo_val_fin + 1):
            for nivel in range(ord(niveles[0]), ord(niveles[-1]) + 1):
                for posicion in range(1, posiciones_val + 1):
                    num_cuerpo = str(cuerpo).zfill(2)  # Rellenar con ceros a la izquierda si es menor a 2 dígitos
                    barcode = f"{pasillo}{num_cuerpo}{chr(nivel)}{posicion}"
                    
                    etiqueta = EtiquetaUbicacionPasillo(BarCode=barcode)
                    
                    etiquetasPasillo_list.append(etiqueta)

                    logger.info(f"Etiqueta generada: {barcode}")


        return generate_pdf417_barcode(etiquetasPasillo_list, tipoproducto) \
        if etiquetasPasillo_list else None


    except Exception as e:
        logger.error(f"Error al obtener Etiquetas Producto Pasillo: {str(e)}")
        raise Exception(f"Error al obtener Etiquetas Producto Pasillo: {str(e)}")



def generate_pdf417_barcode(registros, tipoproducto, debug=True):
    buffer = BytesIO()

    _nivel=None

    # Dimensiones fijas de la etiqueta (50mm x 50mm)
    ANCHO_ETIQUETA = 50 * mm
    ALTO_ETIQUETA = 50 * mm

    c = canvas.Canvas(buffer, pagesize=(ANCHO_ETIQUETA, ALTO_ETIQUETA))
    c.setTitle("Etiquetas PDF417")

    # ---------------------------------------------------------
    # DEFINICIÓN DE LAS 3 ZONAS (Coordenadas Y desde abajo hacia arriba)
    # ---------------------------------------------------------
    # ZONA 3 (Inferior): Descripción -> Y: 0mm a 16mm (Alto: 16 mm)
    Z3_Y = 2 * mm
    Z3_ALTO = 14 * mm

    # ZONA 2 (Media): Código de Barras / BarCode -> Y: 16mm a 28mm (Alto: 12 mm)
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
            c.rect(0, Z2_Y, ANCHO_ETIQUETA, Z2_ALTO)  # Zona 2 (BarCode)
            c.rect(0, Z3_Y, ANCHO_ETIQUETA, Z3_ALTO)  # Zona 3 (Imagen Triangulo)

        # ---------------------------------------------------------
        # ZONA 1 (Superior): Generación de PDF417 con pdf417gen
        # ---------------------------------------------------------
        barcode_data = str(getattr(row, 'PDF417', getattr(row, 'BarCode', ''))).strip()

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
        # ZONA 2 (Media): Código de Barras (BarCode)
        # ---------------------------------------------------------
        style_z2 = ParagraphStyle(
            'Zona2Style',
            fontName='Helvetica-Bold',
            fontSize=18,
            leading=16,
            alignment=TA_CENTER
        )

        bar_code = getattr(row, 'BarCode', '')
        parrafo_z2 = Paragraph(f"<b>{bar_code}</b>", style_z2)

        w_z2, h_z2 = parrafo_z2.wrap(ANCHO_ETIQUETA - (4 * mm), Z2_ALTO)
        pos_y_z2 = Z2_Y + (Z2_ALTO - h_z2) / 2
        parrafo_z2.drawOn(c, 2 * mm, pos_y_z2)
        

        # ---------------------------------------------------------
        # ZONA 3 (Inferior): Descripción
        # ---------------------------------------------------------
        # style_z3 = ParagraphStyle(
        #     'Zona3Style',
        #     fontName='Helvetica',
        #     fontSize=8,
        #     leading=6,
        #     alignment=TA_CENTER
        # )

        # descripcion = getattr(row, 'Descripcion', getattr(row, 'ItemName', ''))
        # parrafo_z3 = Paragraph(f"{descripcion}", style_z3)

        # w_z3, h_z3 = parrafo_z3.wrap(ANCHO_ETIQUETA - (4 * mm), Z3_ALTO)
        # pos_y_z3 = Z3_Y + (Z3_ALTO - h_z3) / 2
        # parrafo_z3.drawOn(c, 2 * mm, pos_y_z3)


       # ---------------------------------------------------------
    # ZONA 3 (Inferior): Dibujo de Triángulos (Arriba y Abajo)
    # ---------------------------------------------------------
    # Configuración de estilos para los triángulos (Fondo negro, borde gris 100,100,100)
        c.setFillColor(colors.black)
        c.setStrokeColor(colors.Color(100/255.0, 100/255.0, 100/255.0))
        c.setLineWidth(0.5)

        # Coordenadas base en la Zona 3 (Centro vertical de Z3 = Z3_Y + Z3_ALTO / 2)
        centro_y = Z3_Y + (Z3_ALTO / 2)
        radio = 7 * mm  # Tamaño del triángulo ajustado al alto de la zona


        if tipoproducto =='HERRAMIENTAS':
            #extraer del barcode el nivel
            _nivel = bar_code[3:4]  # Ajusta el índice según la estructura real del código de barras

            if _nivel =='A':

                # --- TRIÁNGULO 2: Apuntando HACIA ABAJO (Lado derecho, ej. X = 35mm) ---
                cx2 = 25 * mm
                p_down = c.beginPath()
                p_down.moveTo(cx2, centro_y - radio)                  # Vértice inferior (punta)
                p_down.lineTo(cx2 + (radio * 1.5), centro_y + (radio * 0.5))  # Superior derecha
                p_down.lineTo(cx2 - (radio * 1.5), centro_y + (radio * 0.5))  # Superior izquierda
                # p_down.closePath()
                c.drawPath(p_down, fill=1, stroke=1)
        
            else:
                # --- TRIÁNGULO 1: Apuntando HACIA ARRIBA (Lado izquierdo, ej. X = 15mm) ---
                cx1 = 25 * mm
                p_up = c.beginPath()
                p_up.moveTo(cx1, centro_y + radio)                  # Vértice superior (punta)
                p_up.lineTo(cx1 + (radio * 1.5), centro_y - (radio * 0.5))  # Inferior derecha
                p_up.lineTo(cx1 - (radio * 1.5), centro_y - (radio * 0.5))  # Inferior izquierda
                # p_up.closePath()
                c.drawPath(p_up, fill=1, stroke=1)


        if tipoproducto =='REPUESTOS':
                # --- TRIÁNGULO 1: Apuntando HACIA ARRIBA (Lado izquierdo, ej. X = 15mm) ---
            cx1 = 25 * mm
            p_up = c.beginPath()
            p_up.moveTo(cx1, centro_y + radio)                  # Vértice superior (punta)
            p_up.lineTo(cx1 + (radio * 1.5), centro_y - (radio * 0.5))  # Inferior derecha
            p_up.lineTo(cx1 - (radio * 1.5), centro_y - (radio * 0.5))  # Inferior izquierda
            # p_up.closePath()
            c.drawPath(p_up, fill=1, stroke=1)


        if tipoproducto =='ACCESORIOS':
                # --- TRIÁNGULO 2: Apuntando HACIA ABAJO (Lado derecho, ej. X = 35mm) ---
            cx2 = 25 * mm
            p_down = c.beginPath()
            p_down.moveTo(cx2, centro_y - radio)                  # Vértice inferior (punta)
            p_down.lineTo(cx2 + (radio * 1.5), centro_y + (radio * 0.5))  # Superior derecha
            p_down.lineTo(cx2 - (radio * 1.5), centro_y + (radio * 0.5))  # Superior izquierda
            # p_down.closePath()
            c.drawPath(p_down, fill=1, stroke=1)


        c.showPage()

    c.save()

    buffer.seek(0)
    
    return buffer

