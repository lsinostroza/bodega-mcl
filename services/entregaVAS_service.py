from config.conn import get_connection
from models.entregaVAS_model import EntregaVAS

# (Este es tu método actual que trae la Entrega)

def get_entregaVAS():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        
        query = """
                    Select "Creador", "OrdenVenta", "Fecha", "CardCode", "Nombre", "OrdenCompra"
                    , "TipoDocumento", "TipoVenta" as "TipoVenta", "DocEntry", "NumEntrega", "CANCELED"
                    , "FechaEntrega", "VAS", "FolioPref", "FolioNum" 
                    from "CLPRDMAKITA"."MCL_vEntregaVas" 
                    Where "Fecha">= ADD_DAYS(CURRENT_DATE,-EXTRACT(DAY FROM CURRENT_DATE)) 
                    and "Fecha"<=current_date 
                    and "VAS" = 'Y' and "FolioPref"='' and "FolioNum"='' and "U_GeneraDTE" ='' 
                    Union All 
                    Select Distinct UPPER(REPLACE(T4."USER_CODE",'mkt','')) AS "Creador"
                    , T2."DocNum" as "Solicitud", TO_VARCHAR(TO_DATE(T2."DocDate"),'DD-MM-YYYY') as "FechaSolicitud"
                    , T2."CardCode", T2."CardName"
                    , cast(('de ' || T0."Filler" || ' a ' || T0."ToWhsCode") as varchar) as "OrigenDestino"
                    , T2."JrnlMemo" as "TipoDocumento", 'TRASLADOS' as "TipoVenta", T0."DocEntry"
                    , T0."DocNum" as "Transferencia", T0."CANCELED", TO_VARCHAR(TO_DATE(T0."DocDate"),'DD-MM-YYYY') as "FechaTranfer"
                    , case when ifnull(T0."U_PGX_VAS",'')='' then '' else T0."U_PGX_VAS" end  as "VAS"
                    , case when ifnull(T0."U_GeneraDTE",'')='' then '' else T0."U_GeneraDTE" end as "GeneraDTE" 
                    , case when T0."FolioNum" is null then '' else cast(T0."FolioNum" as varchar) end as "FolioNum"
                    From "CLPRDMAKITA"."OWTR" T0
                    INNER JOIN "CLPRDMAKITA"."WTR1" T1 ON T1."DocEntry"=T0."DocEntry" 
                    LEFT JOIN "CLPRDMAKITA"."OWTQ" T2 ON T2."DocEntry"=T1."BaseEntry"
                    LEFT JOIN "CLPRDMAKITA"."OSLP" T3 ON T3."SlpCode" = T0."SlpCode" 
                    LEFT JOIN "CLPRDMAKITA"."OUSR" T4 ON T4."USERID" = T0."UserSign2" 
                    Where T0."CANCELED"='N' and T0."DocStatus" in ('O','C') 
                    and T0."DocDate">= ADD_DAYS(CURRENT_DATE,-EXTRACT(DAY FROM CURRENT_DATE)) 
                    and T0."DocDate"<=current_date 
                    and T0."U_GeneraDTE" is null 
                    and substring(T0."CardCode",1,1)<>'P' and T0."FolioPref" is null and T0."FolioNum" is null
                    and T0."ToWhsCode" not in ('GAT01','BOD01','BOD04','MKT01','MKT02', 'LOG01','LOG02','LOG03','LOG04','COM01','COM02')
 
                """

        cursor.execute(query)
        rows = cursor.fetchall()

        entregavas = []
        for row in rows:
            entregas = EntregaVAS(*row)
            entregavas.append(entregas.to_dict())

        cursor.close()
        conn.close()

        if not entregavas:
            return None
        else:
            return entregavas


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega con VAS (Y): {str(e)}")


