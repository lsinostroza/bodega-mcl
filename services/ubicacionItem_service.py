from config.connSQL import get_connectionSQL
from models.ubicacionItem_model import UbicacionItem
from utils.logger import configurar_logger

logger = configurar_logger()

def get_ubicacion_items(item_code):
    

    #TODO: Reducir el numero de columnas y solo mostrar el detalle de ubicacion y stock, 
    # ya que el resto de la info se puede obtener desde la tabla de productos

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()
        
        query = """ 
                Select distinct u.TipoItem, u.ItemCode, u.UbicaPicking as "Ubicacion",  u.Stock
                , u.Almacen, a.Descripcion
                , case when substring(u.TipoUbicacion,1,1) ='P' then 'Picking'	when substring(u.TipoUbicacion,1,1) ='S' then 'Almacenaje'
                when isnull(u.TipoUbicacion,'') ='' then 'N/A'	else '' end as 'TipoUbicacion'
                , u.CodUbicacion, u.ItemRestringido, u.TransaccionRestringida 
                From SAP.dbo.ItemsUbicacionSAP U
                Left Join SAP.dbo.AlmacenesSAP A on a.CodigoBodega=u.Almacen
                where u.itemCode = ?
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