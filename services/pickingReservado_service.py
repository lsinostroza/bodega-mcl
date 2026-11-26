from config.conn import get_connection
from models.pickingReservado_model import PickingReservado
from utils.logger import configurar_logger

logger = configurar_logger()

def get_pickingReservado(numero_orden):

    if not numero_orden:
        raise ValueError("El número de orden no puede estar vacío.")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                    Select Distinct t5."DocEntry", t5."DocNum" as "OrdenVenta", t5."NumAtCard" as "OrdenCompra" 
                    , TO_VARCHAR(TO_DATE(t5."DocDate"), 'DD-MM-YYYY') as "DocDate"
                    , t5."CardCode", substring(t7."CardFName",1,25) as "Cliente", t9."StreetS" as "Direccion"
                    , case when t9."CityS" = t9."CountyS" then t9."CityS" else (t9."CityS" ||'-'|| t9."CountyS") end as "Destino"
                    , (tp."ACC" ||  tp."RPT" ||  tp."HE") as "Grupo", t6."ItemCode", t6."Quantity", t1."OrderEntry", t1."PickStatus"
                    , case t1."PickStatus" 
                    when 'R' then 'Liberado para Picking'
                    when 'Y' then 'Pickeado'
                    when 'P' then 'Parcialmente Pickeado'
                    when 'D' then 'Parcialmente Entregado'
                    when 'C' then 'Cerrado'
                    else 'Liberado para Picking' 
                    end "EstatusPicking"
                    , t2."AbsEntry" as "Picking", TO_VARCHAR(TO_DATE(t2."PickDate"), 'DD-MM-YYYY')  as "FechaPicking"
                    , t4."ItmsGrpNam" as "TipoProducto", t2."Name" as "Responsable" 
                    , t0."ItemCode", substring(t3."ItemName",1,25) as "Descripcion"
                    , t8."BarCode" as "Ubicacion", t0."RelQtty" as "Reserva", t0."PickQtty" as "Pickeado" 
                    , case when t0."RelQtty" = 0 and t0."PickQtty" <> 0 then t0."PickQtty" else t0."RelQtty" end "Cantidad"
                    , case 
                    when t0."PickQtty" > 0 and t0."PickQtty" <= t6."Quantity" then 'Pickeado'
                    when t0."RelQtty" > 0 and t0."PickQtty" = 0 then 'No Pickeado'
                    when t0."PickQtty" > t6."Quantity" then 'Error Pickeo'
                    else '' end "Pickeo" 
                    From "CLPRDMAKITA"."PKL2" T0 
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T2 on t2."AbsEntry" = t0."AbsEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T1 on T1."AbsEntry" = t0."AbsEntry" and t1."PickEntry" = t0."PickEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OITM" T3 on t3."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OITB" T4 on t4."ItmsGrpCod" = t3."ItmsGrpCod" 
                    LEFT JOIN "CLPRDMAKITA"."ORDR" T5 on t5."DocEntry" = t1."OrderEntry"  
                    LEFT JOIN "CLPRDMAKITA"."RDR1" T6 on t6."DocEntry" = t5."DocEntry" and t6."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OCRD" T7 on t7."CardCode" = t5."CardCode" 
                    LEFT JOIN "CLPRDMAKITA"."OBIN" T8 on T8."AbsEntry" = t0."BinAbs" 
                    LEFT JOIN "CLPRDMAKITA"."RDR12" T9 on t9."DocEntry" = t5."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."MCL_vTipoProductoOV" TP on tp."DocEntry" = t5."DocEntry" 
                    Where t2."AbsEntry" = ? 
                """
        cursor.execute(query, (numero_orden,))
        rows = cursor.fetchall()

        pickingReservado_list = []
        for row in rows:
            pickingReservado = PickingReservado(*row)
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



def get_pickingReservado_tipoproducto(numero_orden, tipo_producto):

    if not numero_orden:
        raise ValueError("El número de orden no puede estar vacío.")

    if not tipo_producto:
        raise ValueError("El tipo de producto no puede estar vacío.")


    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                    Select Distinct t5."DocEntry", t5."DocNum" as "OrdenVenta", t5."NumAtCard" as "OrdenCompra" 
                    , TO_VARCHAR(TO_DATE(t5."DocDate"), 'DD-MM-YYYY') as "DocDate"
                    , t5."CardCode", substring(t7."CardFName",1,25) as "Cliente", t9."StreetS" as "Direccion"
                    , case when t9."CityS" = t9."CountyS" then t9."CityS" else (t9."CityS" ||'-'|| t9."CountyS") end as "Destino"
                    , (tp."ACC" ||  tp."RPT" ||  tp."HE") as "Grupo", t6."ItemCode", t6."Quantity", t1."OrderEntry", t1."PickStatus"
                    , case t1."PickStatus" 
                    when 'R' then 'Liberado para Picking'
                    when 'Y' then 'Pickeado'
                    when 'P' then 'Parcialmente Pickeado'
                    when 'D' then 'Parcialmente Entregado'
                    when 'C' then 'Cerrado'
                    else 'Liberado para Picking' 
                    end "EstatusPicking"
                    , t2."AbsEntry" as "Picking", TO_VARCHAR(TO_DATE(t2."PickDate"), 'DD-MM-YYYY')  as "FechaPicking"
                    , t4."ItmsGrpNam" as "TipoProducto", t2."Name" as "Responsable" 
                    , t0."ItemCode", substring(t3."ItemName",1,25) as "Descripcion"
                    , t8."BarCode" as "Ubicacion", t0."RelQtty" as "Reserva", t0."PickQtty" as "Pickeado" 
                    , case when t0."RelQtty" = 0 and t0."PickQtty" <> 0 then t0."PickQtty" else t0."RelQtty" end "Cantidad"
                    , case 
                    when t0."PickQtty" > 0 and t0."PickQtty" <= t6."Quantity" then 'Pickeado'
                    when t0."RelQtty" > 0 and t0."PickQtty" = 0 then 'No Pickeado'
                    when t0."PickQtty" > t6."Quantity" then 'Error Pickeo'
                    else '' end "Pickeo" 
                    From "CLPRDMAKITA"."PKL2" T0 
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T2 on t2."AbsEntry" = t0."AbsEntry" 
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T1 on T1."AbsEntry" = t0."AbsEntry" and t1."PickEntry" = t0."PickEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OITM" T3 on t3."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OITB" T4 on t4."ItmsGrpCod" = t3."ItmsGrpCod" 
                    LEFT JOIN "CLPRDMAKITA"."ORDR" T5 on t5."DocEntry" = t1."OrderEntry"  
                    LEFT JOIN "CLPRDMAKITA"."RDR1" T6 on t6."DocEntry" = t5."DocEntry" and t6."ItemCode" = t0."ItemCode" 
                    LEFT JOIN "CLPRDMAKITA"."OCRD" T7 on t7."CardCode" = t5."CardCode" 
                    LEFT JOIN "CLPRDMAKITA"."OBIN" T8 on T8."AbsEntry" = t0."BinAbs" 
                    LEFT JOIN "CLPRDMAKITA"."RDR12" T9 on t9."DocEntry" = t5."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."MCL_vTipoProductoOV" TP on tp."DocEntry" = t5."DocEntry" 
                    Where t2."AbsEntry" = ? and t4."ItmsGrpNam" = ? 
                    
                """
        cursor.execute(query, (numero_orden, tipo_producto))
        rows = cursor.fetchall()

        pickingReservado_list = []
        for row in rows:
            pickingReservado = PickingReservado(*row)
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
