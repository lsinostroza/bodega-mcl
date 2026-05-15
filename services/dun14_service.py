from config.conn import get_connection
from models.dun14_model import Dun14

def get_dun14(entidad):

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        if entidad:

            query = """ Select d."U_CardCode" as "Entidad", d."Name" as "Cliente", d."U_ItemCode" as "ItemCode", substring(i."ItemName",1,25) as "ItemName"
                    , d."U_SKUClinete" as "SKU"
                    , d."U_EAN" as "EAN", d."U_DUN14" as "DUN14", d."U_UMP" as "UMP"
                    , d."U_TipoProducto" as "TipoProducto", d."U_TipoItem" as "TipoItem"
                    from "CLPRDMAKITA"."@MCL_DUN14" d 
                    LEFT JOIN "CLPRDMAKITA"."OITM" i on i."ItemCode" = d."U_ItemCode" 
                    Where d."U_CardCode" = ?
                    """

        else:

            query = """ Select d."U_CardCode" as "Entidad", d."Name" as "Cliente", d."U_ItemCode" as "ItemCode", i."ItemName"
                , d."U_SKUClinete" as "SKU"
                , d."U_EAN" as "EAN", d."U_DUN14" as "DUN14", d."U_UMP" as "UMP"
                , d."U_TipoProducto" as "TipoProducto", d."U_TipoItem" as "TipoItem"
                from "CLPRDMAKITA"."@MCL_DUN14" d 
                LEFT JOIN "CLPRDMAKITA"."OITM" i on i."ItemCode" = d."U_ItemCode" 
                """

        cursor.execute(query,(entidad))
        rows = cursor.fetchall()

        codigos = []
        for row in rows:
            dun14 = Dun14(*row)
            codigos.append(dun14.to_dict())

        return codigos

    except Exception as e:
        raise Exception(f"Error al obtener Codigo DUN14 {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
