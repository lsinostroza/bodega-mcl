from config.conn import get_connection
from models.stockItem_model import StockItem
from utils.logger import configurar_logger

logger = configurar_logger()

def get_stock_items(item_code):
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ 
                Select x."TipoProducto", x."ItemCode", x."ItemName"
                , sum(x."BOD01") as "BOD01", sum(x."BOD04") as "BOD04", sum(x."TEM01") as "TEM01"
                , sum(x."ANF01") as "ANF01", sum(x."CPO01") as "CPO01"  
                , x."Alternativo1", x."Alternativo2", x."Reemplazo", x."EAN", x."CategoriaProducto", x."FamiliaProducto"
                from (
                    Select t2."ItmsGrpNam" as "TipoProducto", t0."ItemCode", t1."ItemName"
                    , case when t0."WhsCode"='BOD01' then t0."OnHand" else 0 end as "BOD01"
                    , case when t0."WhsCode"='BOD04' then t0."OnHand" else 0 end as "BOD04"
                    , case when t0."WhsCode"='TEM01' then t0."OnHand" else 0 end as "TEM01"
                    , case when t0."WhsCode"='ANF01' then t0."OnHand" else 0 end as "ANF01"
                    , case when t0."WhsCode"='CPO01' then t0."OnHand" else 0 end as "CPO01"
                    , case when ifnull(t1."U_Alternativo1", '') = '' then '' else t1."U_Alternativo1" end as "Alternativo1"
                    , case when ifnull(t1."U_Alternativo2", '') = '' then '' else t1."U_Alternativo2" end as "Alternativo2"
                    , case when ifnull(t1."U_Reemplazo",'') = '' then '' else t1."U_Reemplazo" end as "Reemplazo"
                    , case when ifnull(t1."CodeBars", '') = '' then '' else t1."CodeBars" end as "EAN"
                    , t1."U_CategoriaProducto" as "CategoriaProducto"
                    , t1."U_SubTipo" as "FamiliaProducto"
                    from "CLPRDMAKITA"."OITW" T0
                    LEFT JOIN "CLPRDMAKITA"."OITM" T1 on t1."ItemCode" = t0."ItemCode"  
                    LEFT JOIN "CLPRDMAKITA"."OITB" T2 on t2."ItmsGrpCod" = t1."ItmsGrpCod"
                    Where t0."ItemCode" = ? 
                    and t0."WhsCode" in ('BOD01','BOD04','TEM01','CPO01','ANF01')
                    ) x 
                Group by x."TipoProducto", x."ItemCode", x."ItemName"
                , x."Alternativo1", x."Alternativo2", x."Reemplazo", x."EAN", x."CategoriaProducto", x."FamiliaProducto"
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