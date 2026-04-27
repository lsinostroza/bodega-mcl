from config.conn import get_connection
from models.invoice_model import Invoice

def get_invoices():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """ Select "DocEntry", "DocNum", TO_VARCHAR("DocDate", 'DD-MM-YYYY') as "FechaDoc", "CardCode", substring("CardName",1,30) CardName, "NumAtCard", "U_NX_Ind", "FolioPref", "FolioNum"
                , Case WHEN "U_NX_Ind"='52' Then 'GUIA DESPACHO' WHEN "U_NX_Ind"='33' THEN 'FACTURA DE VENTA' When "U_NX_Ind"='39' then 'BOLETA DE VENTA' 
                    WHEN "U_NX_Ind"='61' THEN 'NOTA DE CREDITO' WHEN "U_NX_Ind"='56' THEN 'NOTA DE DEBITO' WHEN "U_NX_Ind"='46' THEN 'FACTURA DE COMPRA' 
                    WHEN "U_NX_Ind"='110' THEN 'FACTURA DE EXPORTACION' WHEN "U_NX_Ind"='111' THEN 'NOTA DEBITO EXPORTACION' WHEN "U_NX_Ind"='112' THEN 'NOTA CREDITO EXPORTACION' ELSE 'N/A' END as "DocumentoDTE"
                , CAST(("DocTotal" - "VatSum") as int) "Neto", "U_NXAttPath" as "URL"  
                from CLTSTMAKITA.OINV where "DocDate" >='2025-01-01' and "CANCELED" = 'N' and "DocStatus" in ('O','C') and "DocType"='I' """

        cursor.execute(query)
        rows = cursor.fetchall()

        invoices = []
        for row in rows:
            invoice = Invoice(*row)
            invoices.append(invoice.to_dict())

        cursor.close()
        conn.close()
        return invoices

    except Exception as e:
        raise Exception(f"Error al obtener facturas: {str(e)}")

