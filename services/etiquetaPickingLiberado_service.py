from pdf417gen import encode, render_image
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from config.conn import get_connection
from models.pickingReservado_model import PickingReservado
from utils.logger import configurar_logger
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT


logger = configurar_logger()

def get_pickingReservado_etiquetaPDF(numero_orden):

    if not numero_orden:
        raise ValueError("El número de orden no puede estar vacío.")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                    Select distinct t0."DocEntry", t0."DocNum" as "OrdenVenta", t0."NumAtCard" as "OrdenCompra"
                    , TO_VARCHAR(TO_DATE(t0."DocDate"), 'DD-MM-YYYY') as "DocDate"
                    , t0."CardCode", substring(t9."CardFName",1,25) as "Cliente", t8."StreetS" as "Direccion"
                    , case when t8."CityS" = t8."CountyS" then t8."CityS" else (t8."CityS" ||'-'|| t8."CountyS") end as "Destino"
                    , (tp."ACC" ||  tp."RPT" ||  tp."HE") as "Grupo" , t1."ItemCode" as "ItemSolicitado", t1."Quantity", t2."OrderEntry", t2."PickStatus"
                    , case t2."PickStatus" 
                        when 'R' then 'Liberado para Picking'
                        when 'Y' then 'Pickeado'
                        when 'P' then 'Parcialmente Pickeado'
                        when 'D' then 'Parcialmente Entregado'
                        when 'C' then 'Cerrado'
                        else 'Liberado para Picking' 
                    end "EstatusPicking", t3."AbsEntry" as "Picking"
                    , TO_VARCHAR(TO_DATE(t3."PickDate"), 'DD-MM-YYYY')  as "FechaPicking"
                    , t6."ItmsGrpNam" as "TipoProducto" , t3."Name" as "Responsable" 
                    , t4."ItemCode" as "ItemLiberado", substring(t5."ItemName",1,25) as "Descripcion", t7."BarCode" as "Ubicacion", t4."RelQtty" as "Reserva", t4."PickQtty" as "Pickeado" 
                    , case 
                        when t4."PickQtty" > 0 and t4."PickQtty" <= t1."Quantity" then 'Pickeado'
                        when t4."RelQtty" > 0 and t4."PickQtty" = 0 then 'No Pickeado'
                        when t4."PickQtty" > t1."Quantity" then 'Error Pickeo'
                        else '' end "Pickeo" 
                    From "CLPRDMAKITA"."ORDR" T0 
                    INNER JOIN "CLPRDMAKITA"."RDR1" T1 on t1."DocEntry" = t0."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T2 on t2."OrderEntry" = t1."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T3 on t3."AbsEntry" = t2."AbsEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL2" T4 on t4."AbsEntry" = t3."AbsEntry" and t4."ItemCode" = t1."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OITM" T5 on t5."ItemCode" = t4."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."MCL_vTipoProductoOV" TP on tp."DocEntry" = t1."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OITB" T6 on t6."ItmsGrpCod" = t5."ItmsGrpCod" 
                    LEFT JOIN "CLPRDMAKITA"."OBIN" T7 on T7."AbsEntry" = t4."BinAbs" 
                    LEFT JOIN "CLPRDMAKITA"."RDR12" T8 on t8."DocEntry" = t0."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OCRD" T9 on t9."CardCode" = t0."CardCode" 
                    Where t3."AbsEntry" = ? and t4."RelQtty" <> 0  
                    Order by 2,21

                """
        cursor.execute(query, (numero_orden,))
        rows = cursor.fetchall()

        pickingReservado_list = []

        for row in rows:
            pickingReservado = PickingReservado(*row)
            pickingReservado_list.append(pickingReservado)

        return generate_pdf417_barcode(pickingReservado_list) \
        if pickingReservado_list else None


    except Exception as e:
        logger.error(f"Error al obtener Picking Reservado: {str(e)}")
        raise Exception(f"Error al obtener Picking Reservado: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()



def generate_pdf417_barcode(registros):

    buffer = BytesIO()

    ancho_etiqueta = 50 * mm
    alto_etiqueta = 50 * mm

    c = canvas.Canvas(buffer, pagesize=(ancho_etiqueta, alto_etiqueta))
    c.setTitle("Etiquetas Picking")


    for row in registros:

        style1 = ParagraphStyle(
                    'Etiqueta',
                    fontName='Helvetica',
                    fontSize=7,
                    leading=9,
                    alignment=TA_LEFT

                )

        style2 = ParagraphStyle(
                    'Etiqueta',
                    fontName='Helvetica',
                    fontSize=8,
                    leading=9,
                    alignment=TA_LEFT

                )


        barcode_data = (f"{row.ItemLiberado}")

        texto = f"""
                {row.Cliente}<br/> 
                <b>OrdenVenta: {row.OrdenVenta}</b><br/>
                Fecha: {row.DocDate}<br/>
                OC: {row.OrdenCompra}<br/>
                Dest: {row.Destino}<br/>
                """

        parrafo = Paragraph(texto, style1)

        # Generación PDF417
        codes = encode(barcode_data, columns=3)
        image = render_image(
            codes,
            scale=2,
            padding=4
        )


        img_buffer = BytesIO()
        image.save(img_buffer, format="PNG")
        img_buffer.seek(0)

        texto_x = 2 * mm
        texto_y = 32 * mm #####

        texto_width = 46 * mm
        texto_height = 16 * mm

        w, h = parrafo.wrap(46 * mm, 16 * mm)

        #c.rect(texto_x, texto_y, texto_width, texto_height)

        parrafo.drawOn(
            c,
            texto_x,
            texto_y + (texto_height - h)
        )


        #Items
        texto_x2 = 2 * mm
        texto_y2 = 18 * mm

        texto_width2 = 46 * mm
        texto_height2 = 14 * mm
        
        #c.rect(texto_x2, texto_y2, texto_width2, texto_height2)

        texto2 = f"""
                <b>Picking: {row.Picking}</b> <br/> 
                Grupo: {row.Grupo} | <b>{row.Ubicacion}</b><br/>
                {row.Descripcion}<br/> 
                <b>{row.ItemLiberado}</b><br/>
                Cantidad: {row.Reserva} <br/>
                """

        parrafo2 = Paragraph(texto2, style2)

        w, h = parrafo2.wrap(46 * mm, 21 * mm)

        parrafo2.drawOn(
            c,
            texto_x2,
            texto_y2 + (texto_height2 - h)
        )


        # # Texto inferior
        # c.setFont("Helvetica", 8)
        # c.drawCentredString(texto_width2 / 2, 20 * mm, f"{row.Descripcion}")

        # {row.Descripcion}<br/>
        # <b>{row.ItemLiberado}</b><br/>
        # Cantidad: {row.Reserva} <br/>


        # Imagen código PDF417
        # x = (ancho_etiqueta - barcode_width) / 2
        # y = -5 * mm

        barcode_img = ImageReader(img_buffer)
        barcode_width = 40 * mm
        barcode_height = 11 * mm

        barcode_x = (ancho_etiqueta - barcode_width) / 2
        barcode_y = 5 * mm

        c.drawImage(
            barcode_img,
            barcode_x,
            barcode_y,
            width=barcode_width,
            height=barcode_height

        )

        #c.drawImage(barcode_img, x, y, width=barcode_width, height=barcode_height )

        # # Texto inferior
        # c.setFont("Helvetica", 8)
        # c.drawCentredString(ancho_etiqueta / 2, 5 * mm, f"Qty: {row.Reserva}")

        # Nueva página para la siguiente etiqueta
        c.showPage()

    c.save()

    buffer.seek(0)

    return buffer
