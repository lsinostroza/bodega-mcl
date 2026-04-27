from config.conn import get_connection
from models.entradaMercancia_model import EntradaMercancia

# (Este es tu método actual que trae la Entrega)

def get_entradaMercancia(docnum):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """ Select T0."DocEntry", T0."DocNum", "JrnlMemo" as "TipoDocumento", T0."CANCELED", T0."ObjType"
                , TO_VARCHAR (TO_DATE(T0."DocDate"), 'DD-MM-YYYY') as "DocDate", T0."Ref2"
                , T1."ItemCode", T1."Quantity", T1."WhsCode", T3."ItmsGrpNam" 
                from "CLPRDMAKITA"."OIGN" T0 
                INNER JOIN "CLPRDMAKITA"."IGN1" T1 on T0."DocEntry" = T1."DocEntry" 
                LEFT JOIN "CLPRDMAKITA"."OITM" T2 on T2."ItemCode" = T1."ItemCode" 
                INNER JOIN "CLPRDMAKITA"."OITB" T3 on T3."ItmsGrpCod" = T2."ItmsGrpCod" 
                Where T0."DocNum" = ? """
        
        cursor.execute(query, (docnum))
        rows = cursor.fetchall()

        entradas = []
        for row in rows:
            entrada = EntradaMercancia(*row)
            entradas.append(entrada.to_dict())


        if not entradas:
            return None
        else:
            return entradas


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")


    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
