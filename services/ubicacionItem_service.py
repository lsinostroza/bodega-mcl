from config.conn import get_connection
from models.ubicacionItem_model import UbicacionItem
from utils.logger import configurar_logger

logger = configurar_logger()

def get_ubicacion_items(item_code):
    

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ 
                Select Distinct t3."U_TipoItem" as "TipoItem", t1."ItemCode"
                , case when ifnull(t0."BarCode", '')='' and t1."WhsCode" <>'GAT01' then substring(t0."BinCode", 6) else t0."BarCode" end as "Ubicacion"
                , t1."OnHandQty" as "Stock", t1."WhsCode" as "Almacen"
                , t2."WhsName" as "Descripcion" 
                , t0."BinCode" as "CodUbicacion" 
                , case when substring(t0."AltSortCod",1,1) ='P' then 'Picking'	
                    when substring(t0."AltSortCod",1,1) ='S' then 'Almacenaje'
                    when ifnull(t0."AltSortCod",'') ='' then 'N/A'	else '' end as "TipoUbicacion"
                , case when T0."ItmRtrictT" <> 0 then 'SI' else 'NO' end as "ItemRestringido"
                , case when T0."RtrictType" <> 0 then 'SI' else 'NO' end as "TransaccionRestringida" 
                FROM "CLPRDMAKITA"."OBIN" T0 
                INNER JOIN "CLPRDMAKITA"."OIBQ" T1 ON T1."BinAbs"=t0."AbsEntry"
                LEFT JOIN "CLPRDMAKITA"."OWHS" T2 ON t2."WhsCode" = t0."WhsCode"
                LEFT JOIN "CLPRDMAKITA"."OITM" T3 ON t3."ItemCode" = t1."ItemCode" 
                Where t1."ItemCode" = ? 
                Order by 2 

                """

        cursor.execute(query, (item_code,))
        rows = cursor.fetchall()

        ubicacion_items = []
        for row in rows:
            ubicacion_item = UbicacionItem(*row)
            ubicacion_items.append(ubicacion_item.to_dict())

        return ubicacion_items

    except Exception as e:
        logger.error(f"Error al obtener Ubicacion Items: {str(e)}")
        raise Exception(f"Error al obtener Ubicacion Items: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()