from config.conn import get_connection
from models.item_model import Item

def get_itemcode(itemcode):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """ Select distinct T1."ItmsGrpNam" as "TipoProducto", T0."ItemCode", T0."ItemName", T0."U_CategoriaProducto", T0."SalUnitMsr" as "Unidad"
                , T0."U_TipoItem", T0."U_MasterItem", T0."U_Fabrica", T0."U_Tecnologia"
                , T0."LastPurPrc" as "Costo"
                , T2."WhsCode" as "Bodega"
                , T0."CodeBars" as "CodigoBarra"
                , T3."BinCode" as "UbicacionSAP", SUBSTRING(T3."BinCode",6,8) AS "Ubicacion"
                , (T2."OnHand"-T2."IsCommited") as "Disponible"
                , T2."OnHand" as "Stock", T2."IsCommited" as "Comprometido", T2."OnOrder" as "Arrivos"
                from "CLPRDMAKITA".OITM T0
                inner join "CLPRDMAKITA".OITB T1 on T1."ItmsGrpCod"=T0."ItmsGrpCod"
                left join "CLPRDMAKITA".OITW T2 on T2."ItemCode"=T0."ItemCode" and T2."WhsCode" in ('BOD01')
                left join "CLPRDMAKITA".VBIN T3 on T3."AbsEntry"=T2."DftBinAbs" and T3."WhsCode"=T2."WhsCode"
                WHERE T0."ItemCode" like ? """
        
#        cursor.execute(query, (itemcode.upper(),))
        cursor.execute(query, (f"%{itemcode.upper()}%",))
#        row = cursor.fetchone()
        rows = cursor.fetchall()

        items = []
        for row in rows:
            item = Item(*row)
            items.append(item.to_dict())

        cursor.close()
        conn.close()

        if not items:
            return None
        else:
            return items


    except Exception as e:
        raise Exception(f"Error al obtener el Item: {str(e)}")


