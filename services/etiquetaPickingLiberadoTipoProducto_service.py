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

def get_pickingReservado_etiquetaPDF(numero_orden, tipo_producto):

    if not numero_orden:
        raise ValueError("El número de orden no puede estar vacío.")

    if not tipo_producto:
        raise ValueError("El tipo de producto no puede estar vacío")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        if tipo_producto=="HERRAMIENTAS":

            query = """
                Select Distinct t5."DocEntry", t5."DocNum" as "OrdenVenta", t5."NumAtCard" as "OrdenCompra" 
                    , TO_VARCHAR(TO_DATE(t5."DocDate"), 'DD-MM-YYYY') as "DocDate"
                    , t5."CardCode", substring(t7."CardFName",1,25) as "Cliente", t9."StreetS" as "Direccion"
                    , case when t9."CityS" = t9."CountyS" then t9."CityS" else (t9."CityS" ||'-'|| t9."CountyS") end as "Destino"
                    , (tp."ACC" ||  tp."RPT" ||  tp."HE") as "Grupo"
                    , '' AS "ItemSol", 0 as "Quantity"
					, t1."OrderEntry", t1."PickStatus"
                    , case t1."PickStatus" 
                    when 'R' then 'Liberado para Picking'
                    when 'Y' then 'Pickeado'
                    when 'P' then 'Parcialmente Pickeado'
                    when 'D' then 'Parcialmente Entregado'
                    when 'C' then 'Cerrado'
                    else 'Liberado para Picking' 
                    end "EstatusPicking"
                    , t2."AbsEntry" as "Picking", TO_VARCHAR(TO_DATE(t2."PickDate"), 'DD-MM-YYYY')  as "FechaPicking"
                    , t4."ItmsGrpNam" as "TipoProducto"
                    , t2."Name" as "Responsable"
                    , '' as "ItemPick", '' as "Descripcion"
                    , '' as "Ubicacion", 0 as "Reserva", 0 as "Pickeado" 
                    , 0 as "Cantidad" 
                    , case 
                    when t0."PickQtty" > 0 and t0."PickQtty" <= t6."Quantity" then 'Pickeado'
                    when t0."RelQtty" > 0 and t0."PickQtty" = 0 then 'No Pickeado'
                    when t0."PickQtty" > t6."Quantity" then 'Error Pickeo'
                    else '' end "Pickeo" 
                    From "CLPRDMAKITA"."PKL2" T0 
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T2 on t2."AbsEntry" = t0."AbsEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T1 on T1."AbsEntry" = t0."AbsEntry" and t1."PickEntry" = t0."PickEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OITM" T3 on t3."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OITB" T4 on t4."ItmsGrpCod" = t3."ItmsGrpCod" 
                    LEFT JOIN "CLPRDMAKITA"."ORDR" T5 on t5."DocEntry" = t1."OrderEntry"  
                    LEFT JOIN "CLPRDMAKITA"."RDR1" T6 on t6."DocEntry" = t5."DocEntry" and t6."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OCRD" T7 on t7."CardCode" = t5."CardCode" 
                    LEFT JOIN "CLPRDMAKITA"."OBIN" T8 on T8."AbsEntry" = t0."BinAbs" 
                    LEFT JOIN "CLPRDMAKITA"."RDR12" T9 on t9."DocEntry" = t5."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."MCL_vTipoProductoOV" TP on tp."DocEntry" = t5."DocEntry" 
                    Where t2."AbsEntry" = ? and t4."ItmsGrpNam" = ? 
                    Order by 2

                """

        else:

            query = """
                    Select distinct 
                    t5."DocEntry", t5."DocNum" as "OrdenVenta", t5."NumAtCard" as "OrdenCompra" 
                    , TO_VARCHAR(TO_DATE(t5."DocDate"), 'DD-MM-YYYY') as "DocDate"
                    , t5."CardCode", substring(t7."CardFName",1,25) as "Cliente", t9."StreetS" as "Direccion"
                    , case when t9."CityS" = t9."CountyS" then t9."CityS" else (t9."CityS" ||'-'|| t9."CountyS") end as "Destino"
                    , (tp."ACC" ||  tp."RPT" ||  tp."HE") as "Grupo", t6."ItemCode", t6."Quantity", t1."OrderEntry", t1."PickStatus"
                    , case t1."PickStatus" 
                    when 'R' then 'Liberado para Picking'
                    when 'Y' then 'Pickeado'
                    when 'P' then 'Parcialmente Pickeado'
                    when 'D' then 'Parcialmente Entregado'
                    when 'C' then 'Cerrado'
                    else 'Liberado para Picking' 
                    end "EstatusPicking"
                    , t2."AbsEntry" as "Picking", TO_VARCHAR(TO_DATE(t2."PickDate"), 'DD-MM-YYYY')  as "FechaPicking"
                    , t4."ItmsGrpNam" as "TipoProducto", t2."Name" as "Responsable" 
                    , t0."ItemCode", substring(t3."ItemName",1,25) as "Descripcion"
                    , t8."BarCode" as "Ubicacion", t0."RelQtty" as "Reserva", t0."PickQtty" as "Pickeado" 
                    , case when t0."RelQtty" = 0 and t0."PickQtty" <> 0 then t0."PickQtty" else t0."RelQtty" end "Cantidad" 
                    , case 
                    when t0."PickQtty" > 0 and t0."PickQtty" <= t6."Quantity" then 'Pickeado'
                    when t0."RelQtty" > 0 and t0."PickQtty" = 0 then 'No Pickeado'
                    when t0."PickQtty" > t6."Quantity" then 'Error Pickeo'
                    else '' end "Pickeo" 
                    From "CLPRDMAKITA"."PKL2" T0 
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T2 on t2."AbsEntry" = t0."AbsEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T1 on T1."AbsEntry" = t0."AbsEntry" and t1."PickEntry" = t0."PickEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OITM" T3 on t3."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OITB" T4 on t4."ItmsGrpCod" = t3."ItmsGrpCod" 
                    LEFT JOIN "CLPRDMAKITA"."ORDR" T5 on t5."DocEntry" = t1."OrderEntry"  
                    LEFT JOIN "CLPRDMAKITA"."RDR1" T6 on t6."DocEntry" = t5."DocEntry" and t6."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OCRD" T7 on t7."CardCode" = t5."CardCode" 
                    LEFT JOIN "CLPRDMAKITA"."OBIN" T8 on T8."AbsEntry" = t0."BinAbs" 
                    LEFT JOIN "CLPRDMAKITA"."RDR12" T9 on t9."DocEntry" = t5."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."MCL_vTipoProductoOV" TP on tp."DocEntry" = t5."DocEntry" 
                    Where t2."AbsEntry" = ? and t4."ItmsGrpNam" = ? 
                    Order by 2,21

                """
        cursor.execute(query, (numero_orden, tipo_producto,))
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

    tipo_producto=""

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

        tipo_producto = (f"{row.TipoProducto}")

        if tipo_producto == "HERRAMIENTAS":
            barcode_data = (f"{row.OrdenVenta}")
        else:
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
                Cantidad: {row.Cantidad} <br/>
                """
    
        texto3 = f"""
                <b>Picking: {row.Picking}</b> <br/> 
                Grupo: {row.Grupo} <br/>
                """

            

        if tipo_producto == "HERRAMIENTAS":
            parrafo2 = Paragraph(texto3, style2)
        else:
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
