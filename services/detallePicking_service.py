from config.conn import get_connection
from models.detallePicking_model import DetallePicking

def get_detallePicking(picking):

    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        query = """ Select distinct T0."DocNum", TO_VARCHAR(TO_DATE(T0."DocDate"),'DD-MM-YYYY') as "DocDate", T0."CardCode", T0."CardName", T0."NumAtCard"
                , T6."ItmsGrpNam" as "TipoProducto"
                , T1."ItemCode", T5."ItemName", T1."Quantity" as "Solicitado", T1."U_fuente" as "CodSucursal"
                , T2."AbsEntry" as "Picking", T2."Name" as "Capturador"
                , T4."ItemCode", T4."RelQtty", T4."PickQtty" as "Pickeo" 
                From "CLPRDMAKITA"."ORDR" T0 
                LEFT JOIN "CLPRDMAKITA"."RDR1" T1 ON T1."DocEntry"=T0."DocEntry" 
                LEFT JOIN "CLPRDMAKITA"."OPKL" T2 ON T2."AbsEntry"=T1."PickIdNo" 
                LEFT JOIN "CLPRDMAKITA"."PKL2" T4 ON T4."AbsEntry"=T2."AbsEntry" and T4."ItemCode"=T1."ItemCode" 
                LEFT JOIN "CLPRDMAKITA"."OITM" T5 ON T5."ItemCode"=T1."ItemCode" 
                LEFT JOIN "CLPRDMAKITA"."OITB" T6 on T6."ItmsGrpCod"= T5."ItmsGrpCod" 
                Where T0."DocNum" = ? 
                Group by T0."DocNum", T0."DocDate", T0."CardCode", T0."CardName", T0."NumAtCard"
                , T1."ItemCode", T5."ItemName", T1."Quantity" , T1."U_fuente", T6."ItmsGrpNam" 
                , T2."AbsEntry", T2."Name", T4."ItemCode", T4."RelQtty", T4."PickQtty" 
                
                """

        cursor.execute(query, (picking,))
        rows = cursor.fetchall()

        detalle = []
        for row in rows:
            picking = DetallePicking(*row)
            detalle.append(picking.to_dict())

        return detalle

    except Exception as e:
        raise Exception(f"Error al obtener detalle picking: {str(e)}")
    
   
    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()




