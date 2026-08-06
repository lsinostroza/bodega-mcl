from config.conn import get_connection  
from models.stockTipoProducto_model import StockTipoProducto
from utils.logger import configurar_logger

logger = configurar_logger()

def get_stock_tipo_producto(tipo_producto, almacen=None):

    if not tipo_producto:
        raise ValueError("El tipo de producto no puede estar vacío.")

    
    try:
        conn = get_connection()
        cursor = conn.cursor()

        if almacen:

            query = """ 
                    Select x."TipoProducto", x."ItemCode", x."ItemName"
                    , x."Almacen", x."NombreAlmacen", x."Stock"
                    , x."Alternativo1", x."Alternativo2", x."Reemplazo", x."EAN", x."CategoriaProducto", x."FamiliaProducto"
                    , x."EstadoItem"
                    from (
                        Select t2."ItmsGrpNam" as "TipoProducto", t0."ItemCode", substring(t1."ItemName",1,25) as "ItemName"
                        , t0."WhsCode" as "Almacen", substring(t3."WhsName",1,20) as "NombreAlmacen"
                        , t0."OnHand" as "Stock"
                        , case when ifnull(t1."U_Alternativo1", '') = '' then '' else t1."U_Alternativo1" end as "Alternativo1"
                        , case when ifnull(t1."U_Alternativo2", '') = '' then '' else t1."U_Alternativo2" end as "Alternativo2"
                        , case when ifnull(t1."U_Reemplazo",'') = '' then '' else t1."U_Reemplazo" end as "Reemplazo"
                        , case when ifnull(t1."CodeBars", '') = '' then '' else t1."CodeBars" end as "EAN"
                        , t1."U_CategoriaProducto" as "CategoriaProducto"
                        , t1."U_SubTipo" as "FamiliaProducto"
                        , Case when T1."validFor"='Y' 
                            then 'ACTIVO' when T1."validFor"='N' 
                            then 'INACTIVO' 
                            else '' 
                            end as "EstadoItem" 
                        From "CLPRDMAKITA"."OITW" T0
                        LEFT JOIN "CLPRDMAKITA"."OITM" T1 on t1."ItemCode" = t0."ItemCode"  
                        LEFT JOIN "CLPRDMAKITA"."OITB" T2 on t2."ItmsGrpCod" = t1."ItmsGrpCod" 
                        LEFT JOIN "CLPRDMAKITA"."OWHS" T3 on t3."WhsCode" = t0."WhsCode" 
                        Where t2."ItmsGrpNam" = ? and t0."WhsCode" = ? 
                        and t0."OnHand" <> 0 
                    ) x 
                    Group by x."TipoProducto", x."ItemCode", x."ItemName", x."Almacen", x."Stock", x."NombreAlmacen"
                    , x."Alternativo1", x."Alternativo2", x."Reemplazo", x."EAN", x."CategoriaProducto", x."FamiliaProducto", x."EstadoItem"
                    Order By 2,4

                """
        else:

            query = """ 
                    Select x."TipoProducto", x."ItemCode", x."ItemName"
                    , x."Almacen", x."NombreAlmacen", x."Stock"
                    , x."Alternativo1", x."Alternativo2", x."Reemplazo", x."EAN", x."CategoriaProducto", x."FamiliaProducto"
                    , x."EstadoItem"
                    from (
                        Select t2."ItmsGrpNam" as "TipoProducto", t0."ItemCode", substring(t1."ItemName",1,25) as "ItemName"
                        , t0."WhsCode" as "Almacen", substring(t3."WhsName",1,20) as "NombreAlmacen"
                        , t0."OnHand" as "Stock"
                        , case when ifnull(t1."U_Alternativo1", '') = '' then '' else t1."U_Alternativo1" end as "Alternativo1"
                        , case when ifnull(t1."U_Alternativo2", '') = '' then '' else t1."U_Alternativo2" end as "Alternativo2"
                        , case when ifnull(t1."U_Reemplazo",'') = '' then '' else t1."U_Reemplazo" end as "Reemplazo"
                        , case when ifnull(t1."CodeBars", '') = '' then '' else t1."CodeBars" end as "EAN"
                        , t1."U_CategoriaProducto" as "CategoriaProducto"
                        , t1."U_SubTipo" as "FamiliaProducto"
                        , Case when T1."validFor"='Y' 
                            then 'ACTIVO' when T1."validFor"='N' 
                            then 'INACTIVO' 
                            else '' 
                            end as "EstadoItem" 
                        From "CLPRDMAKITA"."OITW" T0
                        LEFT JOIN "CLPRDMAKITA"."OITM" T1 on t1."ItemCode" = t0."ItemCode"  
                        LEFT JOIN "CLPRDMAKITA"."OITB" T2 on t2."ItmsGrpCod" = t1."ItmsGrpCod" 
                        LEFT JOIN "CLPRDMAKITA"."OWHS" T3 on t3."WhsCode" = t0."WhsCode" 
                        Where t2."ItmsGrpNam" = ?
                        and t0."OnHand" <> 0 
                    ) x 
                    Group by x."TipoProducto", x."ItemCode", x."ItemName", x."Almacen", x."Stock", x."NombreAlmacen"
                    , x."Alternativo1", x."Alternativo2", x."Reemplazo", x."EAN", x."CategoriaProducto", x."FamiliaProducto", x."EstadoItem"
                    Order By 2,4

                """

        cursor.execute(query, (tipo_producto, almacen))
        rows = cursor.fetchall()

        stock_items = []
        for row in rows:
            stock_item = StockTipoProducto(*row)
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