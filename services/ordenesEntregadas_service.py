from config.conn import get_connection
from models.ordenesEntregadas_model import OrdenesEntregadas

def get_ordenesEntregadas():

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ Select distinct  T2."DocNum" as "OrdenVenta", TO_VARCHAR(TO_DATE(T2."DocDate"),'DD-MM-YYYY') as "FechaOrden"
					, T6."CardFName", T2."CardCode", T2."CardName", T2."NumAtCard", T2."U_TipoDoc" as "TipoDocumento"
					, T0."DocEntry", T0."DocNum" as "NumEntrega", TO_VARCHAR(TO_DATE(T0."DocDate"),'DD-MM-YYYY') as "FechaEntrega" 
                    , T5."ItmsGrpNam" as "TipoProducto"
                    , case when ifnull(T0."U_PGX_VAS",'')='' then '' else T0."U_PGX_VAS" end as "VAS"
                    , case when ifnull(T0."U_GeneraDTE",'')='' then '' else T0."U_GeneraDTE" end  as "GeneraDTE"
                    , case when ifnull(T0."FolioNum",0)=0 then 0 else T0."FolioNum" end as "FolioNum" 
                    , case when ifnull(T7."FolioNum",0)=0 then 0 else T7."FolioNum" end as "FolioFactura" 
                    from "CLPRDMAKITA"."ODLN" T0
                    left join "CLPRDMAKITA"."DLN1" T1 on T1."DocEntry"=T0."DocEntry"
                    left join "CLPRDMAKITA"."RDR1" T3 on T3."DocEntry"=T1."BaseEntry" and T3."ItemCode"=T1."ItemCode"
                    left join "CLPRDMAKITA"."ORDR" T2 on T2."DocEntry"=T3."DocEntry"
                    left join "CLPRDMAKITA"."OITM" T4 on T4."ItemCode"=T1."ItemCode"
                    Inner join "CLPRDMAKITA"."OITB" T5 on T5."ItmsGrpCod"=T4."ItmsGrpCod" 
                    left join "CLPRDMAKITA"."OCRD" T6 on T6."CardCode"=T2."CardCode"
                    LEFT JOIN "CLPRDMAKITA"."OINV" T7 on T7."DocEntry" = T1."TrgetEntry"
                    Where T2."DocDate">= ADD_DAYS(CURRENT_DATE,-EXTRACT(DAY FROM CURRENT_DATE)) 
					and T2."DocDate"<=current_date 
					and ifnull(T0."FolioNum",0)=0 and ifnull(T7."FolioNum",0)=0 
					Order By 2 desc """

        cursor.execute(query)
        rows = cursor.fetchall()

        ordenes = []
        for row in rows:
            orden = OrdenesEntregadas(*row)
            ordenes.append(orden.to_dict())

        return ordenes

    except Exception as e:
        raise Exception(f"Error al obtener Ordenes Entregadas: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
