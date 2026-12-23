from config.conn import get_connection
from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

def get_validaOrdenEntregada(orden):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        # 1) Validar si la orden ya existe
        check_query = """
            SELECT COUNT(*) 
            FROM SAP.dbo.OrdenesEntregadas
            WHERE OrdenVenta = ?
        """
        cursor.execute(check_query, (orden,))
        existe = cursor.fetchone()[0]

        if existe > 0:
            logger.info(f"Orden {orden} ya existe en Ordenes con Entrega Cargada")
            return {"OrdenVenta": orden, "estado": "duplicado", "detalle": "La orden ya existe, no se insertó."}

        # 2) Insertar si NO existe
        insert_query = """
                INSERT INTO SAP.dbo.OrdenesEntregadas 
                Select * from openquery(SAPHANA,
                'Select distinct t0."DocEntry",t3."DocNum" as "OrdenVenta",t3."CardCode",t4."CardFName",t4."CardName",t3."NumAtCard",t3."DocDate" as "FechaOrden"
                ,t6."ItmsGrpNam" as "TipoProducto",t2."ItemCode" as "ItemSolicitado", t2."Dscription" as "DescripcionSolicitado"
                ,t2."Quantity" as "QtySolicitado", t1."ItemCode" as "ItemPickeado", t1."Dscription" as "DescripcionPickeado", t1."Quantity" as "QtyPickeado"
                ,T2."U_fuente" as "Local", T2."U_cod_local" as "Tienda", T1."SubCatNum" as "SKU"
                , 0 as "CantidadFinal" 
                , '''' as "Embalaje" 
                , 0 as "NumLPN" 
                , '''' as "Despacho" 
                , cast(substring(T5."CodeBars",1,	13) as varchar) as "EAN13"
                From "CLPRDMAKITA"."ODLN" T0 
                INNER JOIN "CLPRDMAKITA"."DLN1" T1 on t1."DocEntry" = t0."DocEntry" 
                LEFT JOIN "CLPRDMAKITA"."RDR1" T2 on t2."DocEntry" = t1."BaseEntry" and t2."ItemCode"=t1."ItemCode" 
                LEFT JOIN "CLPRDMAKITA"."ORDR" T3 on t3."DocEntry" = t2."DocEntry" 
                LEFT JOIN "CLPRDMAKITA"."OCRD" T4 ON T4."CardCode" = T0."CardCode" 
                LEFT JOIN "CLPRDMAKITA"."OITM" T5 ON T5."ItemCode" = T1."ItemCode" 
                INNER JOIN "CLPRDMAKITA"."OITB" T6 ON T6."ItmsGrpCod" = T5."ItmsGrpCod" 
                Where t3."DocNum" = """ + str(orden) + """
                ') 
                """
        
        cursor.execute(insert_query,)
        conn.commit()

        logger.info(f"Orden Venta {orden} ingresada para validación.")

        return {"OrdenVenta": orden, "estado": "OK", "detalle": "Orden registrada exitosamente."}

    except Exception as e:
        raise Exception(f"Error al cargar validación de Entrega: {str(e)}")

    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass
