from config.conn import get_connection
from models.reporteEntregaVAS_model import ReporteEntregaVAS

# (Este es tu método actual que trae la Entrega)

def get_reporteEntregaVAS():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """ 
                    Select distinct "Creador", "OrdenVenta", "Fecha", "CardCode", "Nombre", "OrdenCompra"
                    , "TipoDocumento", "TipoVenta", "DocEntry", "NumEntrega", "CANCELED", "FechaEntrega", "VAS", "FolioPref", "FolioNum" 
                    , case when "U_GeneraDTE" is null then '' else "U_GeneraDTE" end as "GeneraDTE" 
                    from "CLPRDMAKITA"."MCL_vEntregaVas" 
                    Where "U_GeneraDTE"='OK' 
                    and "Fecha" >= ADD_DAYS(CURRENT_DATE,-EXTRACT(DAY FROM CURRENT_DATE)) 
                    and "Fecha" <= current_date 
                    and "VAS" = 'Y' and "FolioPref"='' and "FolioNum"=''  
                    Union All                
                    Select Distinct
                    UPPER(REPLACE(T4."USER_CODE",'mkt','')) AS "Creador"
                    , T0."DocNum", TO_VARCHAR(TO_DATE(T0."DocDate")) as "Fecha"
                    , T0."CardCode", T0."CardName"
                    , cast(('de ' || T2."Filler" || ' a ' || T2."ToWhsCode") as varchar) as "OCompra"
                    , T0."JrnlMemo" as "TipoDocumento", 'TRASLADOS' as "TipoVenta", T2."DocEntry"
                    , T2."DocNum", T2."CANCELED", TO_VARCHAR(TO_DATE(T2."DocDate")) as "FechaEntrega" 
                    , '' as "VAS", T2."FolioPref", cast(T2."FolioNum" as varchar) as "FolioNum"
                    , case when T2."U_GeneraDTE" is null then '' else T2."U_GeneraDTE" end as "GeneraDTE" 
                    from "CLPRDMAKITA"."OWTQ" T0
                    INNER Join "CLPRDMAKITA"."WTQ1" T1 on T1."DocEntry"=T0."DocEntry" 
                    LEFT Join "CLPRDMAKITA"."OWTR"  T2 on T2."DocEntry" = T1."TrgetEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OSLP" T3 ON T3."SlpCode" = T0."SlpCode" 
                    LEFT JOIN "CLPRDMAKITA"."OUSR" T4 ON T4."USERID" = T0."UserSign2" 
                    Where T0."CANCELED"='N' and T0."DocStatus" in ('O','C') 
                    and T0."DocDate">= ADD_DAYS(CURRENT_DATE,-EXTRACT(DAY FROM CURRENT_DATE)) 
                    and T0."DocDate"<=current_date 
                    and T2."U_GeneraDTE"='OK'  
                """
        
        cursor.execute(query)
        rows = cursor.fetchall()

        entregasok = []
        for row in rows:
            entregaok = ReporteEntregaVAS(*row)
            entregasok.append(entregaok.to_dict())

        cursor.close()
        conn.close()

        if not entregasok:
            return None
        else:
            return entregasok


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")


