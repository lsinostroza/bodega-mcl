from config.conn import get_connection
from models.codigoBarra_model import CodigoBarra
from utils.logger import configurar_logger

logger = configurar_logger()

def get_obtener_codigos_barra(card_code):

    if not card_code:
        raise ValueError("El parámetro 'card_code' es obligatorio.")
    

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                Select distinct t0."ItemCode", substring(t0."ItemName",1,25) as "Descripcion", t0."CodeBars" as "CodigoBarra" 
                    , t1."U_EAN" as "EAN", t1."U_DUN14" as "DUN14", t1."U_UMP" as "UMP", t2."ItmsGrpNam" as "TipoProducto" 
                    , t1."U_SKUClinete" as "SKUCliente", t1."Name" as "Cliente", t1."U_CardCode" as "CardCode"
                    From "CLPRDMAKITA"."@MCL_DUN14" T1
                    LEFT JOIN "CLPRDMAKITA"."OITM" T0 on t0."ItemCode"=t1."U_ItemCode"
                    LEFT JOIN "CLPRDMAKITA"."OITB" T2 on t2."ItmsGrpCod" = t0."ItmsGrpCod"
                    where t1."U_CardCode" = ?
                    order by 10,7,1 
                """
        
        cursor.execute(query, (card_code,))
        rows = cursor.fetchall()

        codigosbarra_list = []

        for row in rows:
            codigobarra = CodigoBarra(*row)
            codigosbarra_list.append(codigobarra.to_dict())

        if not codigosbarra_list:
            return None
        else:
            return codigosbarra_list


    except Exception as e:
        logger.error(f"Error al obtener Codigo de barra: {str(e)}")
        raise Exception(f"Error al obtener Codigo de barra: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()


