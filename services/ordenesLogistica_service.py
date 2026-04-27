from config.conn import get_connection
from models.ordenesLogistica_model import OrdenesLogistica

def get_ordenesLogistica():

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ Select distinct T0."DocEntry" , T0."DocNum", TO_VARCHAR (TO_DATE(T0."DocDate"), 'DD-MM-YYYY') as "DocDate", T0."CardCode"
, T0."CardName", cast(T0."NumAtCard" as varchar) as "NumAtCard", T1."PickIdNo", T9."ItmsGrpNam" as "TipoProducto" 
    from "CLPRDMAKITA"."ORDR" T0
    inner join "CLPRDMAKITA"."RDR1" T1 on T1."DocEntry"=T0."DocEntry"
    left join  "CLPRDMAKITA"."OPKL" T2 on T2."AbsEntry"=T1."PickIdNo"
    inner JOIN "CLPRDMAKITA"."OITM" T8 ON T8."ItemCode"=T1."ItemCode"
    inner JOIN "CLPRDMAKITA"."OITB" T9 on T9."ItmsGrpCod"= T8."ItmsGrpCod"
    WHERE T0."ObjType"=17 and T0."CANCELED"='N' and T0."DocStatus" in ('O','C') and T0."DocType"='I' and T1."PickIdNo"<>0 
    and T9."ItmsGrpNam" in ('ACCESORIOS','REPUESTOS','HERRAMIENTAS') 
	and T0."DocDate" >= ADD_DAYS(CURRENT_DATE, -35) Order by 1 DESC """

        cursor.execute(query)
        rows = cursor.fetchall()

        ordenes = []
        for row in rows:
            orden = OrdenesLogistica(*row)
            ordenes.append(orden.to_dict())

        return ordenes

    except Exception as e:
        raise Exception(f"Error al obtener Ordenes: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
