from config.conn import get_connection
from models.obtenerEntregaOV_model import ObtenerEntregaOV

# (Este es tu método actual que trae la Entrega)

def get_obtener_entregaov(docnum):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """ Select Distinct T0."DocEntry", T0."DocNum", T0."CANCELED", T0."DocStatus", T0."ObjType", T1."BaseRef" 
                from "CLPRDMAKITA"."ODLN" T0
                INNER JOIN "CLPRDMAKITA"."DLN1" T1 ON T1."DocEntry"=T0."DocEntry" 
                where T1."BaseRef" = ?  
                """
        
        cursor.execute(query, (docnum))
        rows = cursor.fetchall()

        entregas = []
        for row in rows:
            entrega = ObtenerEntregaOV(*row)
            entregas.append(entrega.to_dict())


        if not entregas:
            return None
        else:
            return entregas


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")


    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
