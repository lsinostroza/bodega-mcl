from config.connSQL import get_connectionSQL
from datetime import datetime
import base64
from utils.logger import configurar_logger


logger = configurar_logger()

def cerrar_picking(orden, embalaje, items):
    """
    Valida revisión (lado servidor), marca cierre y puede generar etiqueta (PDF base64).
    items: [{ "itemcode": "...", "tope": 10, "revisado": 10 }, ...]
    """
    conn = None
    cursor = None

    logger.info(f"Cerrando Picking {orden}")

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        # 1) Recalcular totales desde DB (robustez)
        codigos = [str(it.get("itemcode")).strip() for it in items if it.get("itemcode")]
        if not codigos:
            return {"status": "error", "message": "No hay items para validar."}

        q = f"""
            SELECT e.CardCode, substring(e.CardFName,1,25) as 'CardFName', cast(e.NumAtCard as varchar) as 'NumAtCard',
                e.ItemSolicitado,
                SUM(CAST(e.QtySolicitado AS FLOAT)) AS SumSolicitado,
                SUM(CAST(e.QtyPickeado AS FLOAT))  AS SumPickeado
                , c.Address, c.County, c.City
            FROM Sap.dbo.OrdenesEntregadas e
            LEFT JOIN sap.dbo.Clientes c on c.CardCode=e.CardCode
            WHERE OrdenVenta = ?
              AND e.ItemSolicitado IN ({','.join('?' * len(codigos))}) 
              AND e.TipoProducto NOT IN ('SERVICIOS') 
            GROUP BY e.ItemSolicitado, e.CardCode, e.CardFName, e.NumAtCard, c.Address, c.County, c.City
        """
        params = [orden] + codigos
        cursor.execute(q, params)
        rows = cursor.fetchall()

        agg = {}
        for r in rows:
            card_code= r[0]
            nom_clte=r[1]
            oc_clte=r[2]
            itemcode = r[3]
            sumSol = float(r[4] or 0)
            sumPick = float(r[5] or 0)
            address = r[6]
            county = r[7]
            city = r[8]

            agg[itemcode] = {
                "sumSolicitado": sumSol,
                "sumPickeado": sumPick,
                "tope": sumPick, #min(sumSol, sumPick),
                "excesoPicking": max(sumPick, sumSol) #max(0.0, sumPick - sumSol)
            }

        # 2) Validar revisado == tope, y sin excesos reales
        faltantes, excesosRev, excesosReal = [], [], []
        for it in items:
            code = str(it["itemcode"]).strip()
            revisado = float(it.get("revisado", 0))
            server = agg.get(code, {"tope": 0, "sumSolicitado": 0, "sumPickeado": 0, "excesoPicking": 0})
            tope = float(server["tope"])
            exceso_real = float(server["excesoPicking"])

            if exceso_real > tope:
                excesosReal.append({"itemcode": code, "sol": server["sumSolicitado"], "pick": server["sumPickeado"]})

            if revisado <= tope:
                faltantes.append({"itemcode": code, "revisado": revisado, "tope": tope})
            elif revisado > tope:
                excesosRev.append({"itemcode": code, "revisado": revisado, "tope": tope})

        if excedos := len(excesosReal):
            return {
                "status": "error",
                "message": f"Exceso real de picking en {excedos} item(s).",
                "excesos_real": excesosReal
            }
        
        #if faltantes or excesosRev:
        #    return {
        #        "status": "error",
        #        "message": "Inconsistencias de revisión.",
        #        "faltantes": faltantes,
        #        "excesos_revision": excesosRev
        #    }

        logger.info(f"Cerrando Picking {orden} en validacion faltantes {faltantes} y excesos {excesosRev} ")

        # 3) Marcar cierre en BD (ajusta a tu modelo)
        # Ejemplo: tabla de encabezado y bitácora de cierre
        cursor.execute("""
                UPDATE Sap.dbo.OrdenesEntregadas
                SET Despacho = 'S', Embalaje = ?
                WHERE OrdenVenta = ?
            """, (embalaje.get("tipo"), orden))

        #(embalaje.get("tipo"), int(embalaje.get("cantidad", 0)), float(embalaje.get("peso", 0.0)), orden))

        cursor.execute("""
            INSERT INTO Sap.dbo.PickingFinalizado (OrdenVenta, TipoEmbalaje, Cantidad, Peso, Fecha)
            VALUES (?,?,?,?, GETDATE())
        """, (orden, embalaje.get("tipo"), int(embalaje.get("cantidad", 0)), float(embalaje.get("peso", 0.0))))

        conn.commit()

        logger.info(f"Cerrando Picking {orden} Actualizando BD ")

        # 4) Generar etiqueta (PDF base64 simple). Puedes reemplazar por tu generador real.
        etiqueta_b64 = generar_pdf_etiqueta_base64(orden, embalaje, card_code, nom_clte, oc_clte, address, county, city)

        return etiqueta_b64  # Devuelve el PDF en base64 para que la ruta lo envíe como archivo

        # return {
        #     "status": "success",
        #     "message": "Cierre ejecutado correctamente.",
        #     "orden": orden,
        #     "etiqueta_pdf_base64": etiqueta_b64
        #     # o "etiqueta_url": f"http://tu-servidor/etiquetas/{orden}.pdf"
        # }

    except Exception as e:
        if conn: conn.rollback()
        return {"status": "error", "message": str(e)}
    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()


#def generar_pdf_etiqueta_base64(orden, embalaje, card_code, nom_clte, oc_clte):
#    logger.info(f"Etiquetas OV: {orden} embalaje: {embalaje}")
#
#    from io import BytesIO
#    import base64
#    from reportlab.pdfgen import canvas
#    from reportlab.lib.units import cm  # Importamos cm para facilitar la conversión
#
#    buffer = BytesIO()
#    
#    # --- AJUSTE DE TAMAÑO ---
#    # Definimos el tamaño: 100cm de ancho por 50cm de alto
#    ancho = 10 * cm
#    alto = 5 * cm
#    custom_size = (ancho, alto)
#    
#    c = canvas.Canvas(buffer, pagesize=custom_size)
#    
#    # Coordenadas iniciales (y empieza desde abajo hacia arriba)
#    y = alto - 20  # Un margen desde el borde superior
#    
#    # Contenido del PDF
#    c.setFont("Helvetica-Bold", 12)
#    c.drawString(10, y, f"PEDIDO N° {orden}")
#    y -= 28
#
#    c.setFont("Helvetica", 10)
#    c.drawString(10, y, f"Cliente: {card_code} {nom_clte}")
#    y -= 15
#    c.drawString(10, y, f"OC: {oc_clte}")
#    y -= 15
#
#    #info_embalaje = f"Embalaje: {embalaje.get('tipo')} Bultos: {embalaje.get('cantidad')} Peso Total (kg): {embalaje.get('peso')}"
#    #c.drawString(40, y, info_embalaje)
#    #y -= 18
#
#    c.drawString(10, y, f"Bultos: {embalaje.get('cantidad')}"); y -= 15
#    c.drawString(10, y, f"Peso (kg): {embalaje.get('peso')}"); y -= 15
#
#    c.showPage()
#    c.save()
#    
#    b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
#    buffer.close()
#    return b64


def generar_pdf_etiqueta_base64(orden, embalaje, card_code, nom_clte, oc_clte, address, county, city):

    from io import BytesIO
    import base64
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import cm
    from reportlab.graphics.barcode import qr
    from reportlab.graphics.shapes import Drawing 
    from reportlab.graphics import renderPDF
    from pdf417gen import encode, render_image
    from io import BytesIO
    from reportlab.pdfgen import canvas
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT


    buffer = BytesIO()
    
    # --- NUEVAS MEDIDAS: 10cm x 5cm ---
    ancho_puntos = 10 * cm
    alto_puntos = 5 * cm
    c = canvas.Canvas(buffer, pagesize=(ancho_puntos, alto_puntos))

    # Márgenes mínimos para aprovechar el espacio pequeño
    margen_x = 0.3 * cm
    margen_y = 0.3 * cm
    ancho_util = ancho_puntos - (2 * margen_x)
    alto_util = alto_puntos - (2 * margen_y)
    
    # --- 1. DIBUJAR CELDAS (RECTÁNGULOS) ---
    c.setLineWidth(0.8) # Línea más delgada para tamaño pequeño
    
    # Celda Superior (Título y Orden) - 1.2 cm de alto
    c.rect(margen_x, alto_puntos - 1.5 * cm, ancho_util, 1.2 * cm) 
    
    # Celda Media (Datos Cliente) - 1.8 cm de alto
    c.rect(margen_x, alto_puntos - 3.4 * cm, ancho_util, 1.8 * cm)
    
    # Celda Inferior Izquierda (Detalles Embalaje)
    c.rect(margen_x, margen_y, ancho_util * 0.65, 1.3 * cm)
    
    # Celda Inferior Derecha (QR)
    c.rect(margen_x + (ancho_util * 0.65), margen_y, ancho_util * 0.35, 1.3 * cm)

    # --- 2. INSERTAR TEXTO (FUENTES AJUSTADAS) ---
    # Título Principal
    c.setFont("Helvetica-Bold", 9) 
    c.drawString(margen_x + 0.1*cm, alto_puntos - 1*cm, f"ORDEN DE VENTA: {orden}")

    # Datos Cliente
    style1 = ParagraphStyle(
                        'Etiqueta',
                        fontName='Helvetica',
                        fontSize=9,
                        leading=9,
                        alignment=TA_LEFT
    
                    )

    from reportlab.platypus import Paragraph

    texto = (
        f"Cliente: {card_code} | {nom_clte[:35]}<br/>"
        f"OC: {oc_clte}<br/>"
        f"Direccion: {address}<br/>"
        f"Comuna: {county}<br/>"
        f"Ciudad: {city}"
    )

    parrafo = Paragraph(texto, style1)

    # ancho_max = ancho_etiqueta - (2 * margen_x), alto_texto = parrafo.wrapOn(c, ancho_max, alto_puntos)
    # parrafo.drawOn(c, margen_x + 0.1 * cm, alto_puntos - 2.5 * cm - (2 * margen_y))

    texto = f"""
                Cliente: {card_code} | {nom_clte[:35]}<br/>
                OC: {oc_clte}<br/>
                Direccion: {address}<br/>
                Comuna: {county}<br/>
                Ciudad: {city}<br/>
                """

    parrafo = Paragraph(texto, style1)
    c.drawString(margen_x + 0.1*cm, alto_puntos - 2.5*cm, parrafo.drawOn(c, margen_x + 0.1*cm, alto_puntos - 2.5*cm))  # Ajusta la posición según sea necesario

    
    # Datos Embalaje
    c.setFont("Helvetica-Bold", 9)
    c.drawString(margen_x + 0.1*cm, 1.2 * cm, f"Embalaje: {embalaje.get('tipo').upper()}")
    c.drawString(margen_x + 0.1*cm, 0.8 * cm, f"Bultos: {embalaje.get('cantidad')}")
    c.drawString(margen_x + 0.1*cm, 0.4 * cm, f"Peso: {embalaje.get('peso')} KG")

    # --- 3. GENERAR CÓDIGO QR ---
    # El QR ahora debe ser pequeño (aprox 1.1 cm)
    qr_code = qr.QrCodeWidget(str(orden))
    bounds = qr_code.getBounds()
    width = bounds[2] - bounds[0]
    height = bounds[3] - bounds[1]
    
    size_qr = 1.1 * cm
    d = Drawing(size_qr, size_qr, transform=[size_qr/width, 0, 0, size_qr/height, 0, 0])
    d.add(qr_code)
    
    # Posicionar QR centrado en su celda
    renderPDF.draw(d, c, margen_x + (ancho_util * 0.72), 0.4 * cm)

    c.showPage()
    c.save()
    
    b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
    buffer.close()
    return b64