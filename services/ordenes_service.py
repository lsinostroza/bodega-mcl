from config.conn import get_connection
from models.ordenes_model import Ordenes

def get_ordenes():

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ Select distinct T0."DocEntry", T0."DocNum", TO_VARCHAR (TO_DATE(T0."DocDate"), 'DD-MM-YYYY') as "Fecha", T0."CardCode", T0."CardName"
                , T0."NumAtCard" as "FolioExterno"
                , case when T0."U_TipoVta"='1' then 'CrossDocking' 
                    when T0."U_TipoVta"='2' then 'Local' when T0."U_TipoVta"='3' then 'A Pedido' 
                    when T0."U_TipoVta"='4' then 'Arriendo' when T0."U_TipoVta"='5' then 'Internet' 
                    else 'No Aplica' end as "TipoVenta"
                From "CLPRDMAKITA"."ORDR" T0 WHERE T0."DocDate">= ADD_DAYS(current_date, -15) 
                Order by 1 desc """

        cursor.execute(query)
        rows = cursor.fetchall()

        ordenes = []
        for row in rows:
            orden = Ordenes(*row)
            ordenes.append(orden.to_dict())

        return ordenes

    except Exception as e:
        raise Exception(f"Error al obtener Ordenes: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
