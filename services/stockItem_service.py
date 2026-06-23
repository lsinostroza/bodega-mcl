from config.connSQL import get_connectionSQL
from models.stockItem_model import StockItem
from utils.logger import configurar_logger

logger = configurar_logger()

def get_stock_items(item_code):
    
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()
        
        #TODO: agregar data del producto que tiene las ubicaciones

        query = """ 
                Select s.TipoProducto, s.ItemCode, s.Descripcion, s.ENEA, s.TEMUCO, s.COPIAPO
                , p.Alternativo1, p.Alternativo2, p.Reemplazo, p.EAN, p.CategoriaProducto,p.FamiliaProducto
                from SAP.dbo.StockBodegaVentas01 s
                LEFT JOIN SAP.dbo.Productos p on p.ItemCode=s.ItemCode
                where s.itemCode = ?

             """

        cursor.execute(query, (item_code,))
        rows = cursor.fetchall()

        stock_items = []
        for row in rows:
            stock_item = StockItem(*row)
            stock_items.append(stock_item.to_dict())

        return stock_items

    except Exception as e:
        logger.error(f"Error al obtener Stock Items: {str(e)}")
        raise Exception(f"Error al obtener Stock Items: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()