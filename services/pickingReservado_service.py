from config.conn import get_connection
import models.pickingReservado_model as pickingReservado_model
from utils.logger import configurar_logger

logger = configurar_logger()

def get_pickingReservado(numero_orden):

    if not numero_orden:
        raise ValueError("El número de orden no puede estar vacío.")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                    Select distinct t0."DocEntry", t0."DocNum" as "OrdenVenta", t0."NumAtCard" as "OrdenCompra"
                    , TO_VARCHAR(TO_DATE(t0."DocDate"), 'DD-MM-YYYY') as "DocDate"
                    , t0."CardCode", substring(t9."CardFName",1,25) as "Cliente", t8."StreetS" as "Direccion"
                    , case when t8."CityS" = t8."CountyS" then t8."CityS" else (t8."CityS" ||'-'|| t8."CountyS") end as "Destino"
                    , (tp."ACC" ||  tp."RPT" ||  tp."HE") as "Grupo" , t1."ItemCode", t1."Quantity", t2."OrderEntry", t2."PickStatus"
                    , case t2."PickStatus" 
                        when 'R' then 'Liberado para Picking'
                        when 'Y' then 'Pickeado'
                        when 'P' then 'Parcialmente Pickeado'
                        when 'D' then 'Parcialmente Entregado'
                        when 'C' then 'Cerrado'
                        else 'Liberado para Picking' 
                    end "EstatusPicking", t3."AbsEntry" as "Picking"
                    , TO_VARCHAR(TO_DATE(t3."PickDate"), 'DD-MM-YYYY')  as "FechaPicking"
                    , t6."ItmsGrpNam" as "TipoProducto" , t3."Name" as "Responsable" 
                    , t4."ItemCode", substring(t5."ItemName",1,25) as "Descripcion", t7."BarCode" as "Ubicacion", t4."RelQtty" as "Reserva", t4."PickQtty" as "Pickeado" 
                    , case 
                        when t4."PickQtty" > 0 and t4."PickQtty" <= t1."Quantity" then 'Pickeado'
                        when t4."RelQtty" > 0 and t4."PickQtty" = 0 then 'No Pickeado'
                        when t4."PickQtty" > t1."Quantity" then 'Error Pickeo'
                        else '' end "Pickeo" 
                    From "CLPRDMAKITA"."ORDR" T0 
                    INNER JOIN "CLPRDMAKITA"."RDR1" T1 on t1."DocEntry" = t0."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T2 on t2."OrderEntry" = t1."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T3 on t3."AbsEntry" = t2."AbsEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL2" T4 on t4."AbsEntry" = t3."AbsEntry" and t4."ItemCode" = t1."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OITM" T5 on t5."ItemCode" = t4."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."MCL_vTipoProductoOV" TP on tp."DocEntry" = t1."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OITB" T6 on t6."ItmsGrpCod" = t5."ItmsGrpCod" 
                    LEFT JOIN "CLPRDMAKITA"."OBIN" T7 on T7."AbsEntry" = t4."BinAbs" 
                    LEFT JOIN "CLPRDMAKITA"."RDR12" T8 on t8."DocEntry" = t0."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OCRD" T9 on t9."CardCode" = t0."CardCode" 
                    Where t3."AbsEntry" = ? --and t4."RelQtty" <> 0  
                    Order by 2,21

                """
        cursor.execute(query, (numero_orden,))
        rows = cursor.fetchall()

        pickingReservado_list = []
        for row in rows:
            pickingReservado = pickingReservado_model.PickingReservado(*row)
            pickingReservado_list.append(pickingReservado.to_dict())
        return pickingReservado_list

    except Exception as e:
        logger.error(f"Error al obtener Picking Reservado: {str(e)}")
        raise Exception(f"Error al obtener Picking Reservado: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
