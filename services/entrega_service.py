from config.conn import get_connection
from models.entrega_model import Entrega

# (Este es tu método actual que trae la Entrega)

def get_entrega(docnum):
    try:
        conn = get_connection()
        cursor = conn.cursor()

    #    query = """ Select DocEntry, NumEntrega, OrdenVenta, CardCode, CardName, NumAtCard
    #        , TipoProducto, ItemCode, Descripcion, Quantity, Local, Tienda, SKU, CantidadFinal, Embalaje, NumLPN, Despacho, EAN13 
    #        From SAP.dbo.EntregasSAP Where OrdenVenta = ?  Order by 11 """


        query = """
                    Select distinct T0."DocEntry", T0."DocNum" as "NumEntrega", T2."DocNum" as "OrdenVenta", T2."CardCode", T2."CardName", T2."NumAtCard"  
                    , T5."ItmsGrpNam" as "TipoProducto", T1."ItemCode", substring(T1."Dscription",1,25) "Descripcion", cast(T1."Quantity" as int) as "Quantity", T1."U_fuente" as "Local", T1."U_cod_local" as "Tienda"
                    , T3."SubCatNum" as "SKU", 0 as "CantidadFinal", '' as "Embalaje", 0 as "NumLPN", '' as "Despacho", cast(T4."CodeBars" as varchar) as "EAN13" 
                    from "CLPRDMAKITA"."ODLN" T0
                    left join "CLPRDMAKITA"."DLN1" T1 on T1."DocEntry"=T0."DocEntry"
                    left join "CLPRDMAKITA"."RDR1" T3 on T3."DocEntry"=T1."BaseEntry" and T3."ItemCode"=T1."ItemCode"
                    left join "CLPRDMAKITA"."ORDR" T2 on T2."DocEntry"=T3."DocEntry"
                    left join "CLPRDMAKITA"."OITM" T4 on T4."ItemCode"=T1."ItemCode"
                    Inner join "CLPRDMAKITA"."OITB" T5 on T5."ItmsGrpCod"=T4."ItmsGrpCod" 
                    Where t0."CANCELED" = 'N' 
                    and T2."DocNum" = ?

                """

        cursor.execute(query, (docnum))
        rows = cursor.fetchall()

        entregas = []
        for row in rows:
            entrega = Entrega(*row)
            entregas.append(entrega.to_dict())

        cursor.close()
        conn.close()

        if not entregas:
            return None
        else:
            return entregas


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")


