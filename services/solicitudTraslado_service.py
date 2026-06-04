from config.conn import get_connection
from models.solicitudTraslado_model import SolicitudTraslado

# (Este es tu método actual que trae la Entrega)

def get_solicitudes():
    """ Método para obtener las Solicitudes de Traslado """
    
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                   Select Distinct T0."DocEntry" , T0."DocNum" as "Solicitud", TO_VARCHAR(TO_DATE(T0."DocDate"),'DD-MM-YYYY')  as "FechaSolicitud", T0."CANCELED", T0."Filler" as "Origen", T0."ToWhsCode" as "Destino"
                    , T4."AbsEntry" as "Picking", TO_VARCHAR(TO_DATE(T4."PickDate"),'DD-MM-YYYY') as "FechaPicking"
                    , Case T4."Status" When 'R'  then 'Liberado' When 'Y'  then 'Asigando' When 'P'  then 'Asignacion Parcial' When 'D'  then 'Entrega Parcial' When 'C'  then 'Cerrado' else 'Liberado' end as "Status" 
                    , T4."Name" as "Pickeador"
                    From "CLPRDMAKITA"."OWTQ" T0
                    LEFT JOIN "CLPRDMAKITA"."WTQ1" T1 ON T1."DocEntry"=T0."DocEntry"
                    LEFT JOIN "CLPRDMAKITA"."PKL1" T2 ON T2."OrderEntry"=T0."DocEntry"
                    INNER JOIN "CLPRDMAKITA"."PKL2" T3 ON T3."AbsEntry"=T2."AbsEntry" and T3."ItemCode"=T1."ItemCode"
                    LEFT JOIN "CLPRDMAKITA"."OPKL" T4 ON T4."AbsEntry"=T3."AbsEntry" 
                    Where T0."CANCELED"='N' and T0."DocStatus" in ('O','C') 
                    and T0."DocDate" >= ADD_DAYS(CURRENT_DATE, -30)
                    Order by 3 desc 
                """

        cursor.execute(query)
        rows = cursor.fetchall()

        solicitudes = []
        for row in rows:
            solicitud = SolicitudTraslado(*row)
            solicitudes.append(solicitud.to_dict())


        if not solicitudes:
            return None
        else:
            return solicitudes


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")


    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
