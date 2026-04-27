from config.connSQL import get_connectionSQL
from models.ordenEntregadaValidada_model import OrdenEntregadaValidada

def get_ordenEntregadaValidada(orden):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()
        
        query = """ Select Distinct DocEntry, OrdenVenta, CardCode, CardFName, CardName, NumAtCard 
                    , convert(varchar,FechaOrden,105) as 'FechaOrden'  
                    from sap.dbo.OrdenesEntregadas 
                    where OrdenVenta=? 
                 """

        cursor.execute(query, (orden))
        rows = cursor.fetchall()

        ordenes = []
        for row in rows:
            orden = OrdenEntregadaValidada(*row)
            ordenes.append(orden.to_dict())

        return ordenes

    except Exception as e:
        raise Exception(f"Error al obtener Orden Entregada: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
