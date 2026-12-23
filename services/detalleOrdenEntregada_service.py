from config.connSQL import get_connectionSQL
from models.detalleOrdenEntregada_model import DetalleOrdenEntregada

# (Este es tu método actual que trae el Detalle de la Entrega)

def get_detalleOrdenEntregada(orden):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """
                   Select Id, DocEntry,OrdenVenta,TipoProducto,ItemSolicitado,substring(DescripcionSolicitado,1,25) as DescripcionSolicitado, QtySolicitado
                    ,ItemPickeado, substring(DescripcionPickeado,1,25) as DescripcionPickeado,QtyPickeado,Local,Tienda,SKU,CantidadFinal,Embalaje,NumLPN,Despacho,EAN13 
                    from Sap.dbo.OrdenesEntregadas 
                    where OrdenVenta = ?  
                    and TipoProducto <> 'SERVICIOS'
                """

        cursor.execute(query,(orden))
        rows = cursor.fetchall()

        detalleEntrega = []
        for row in rows:
            entrega = DetalleOrdenEntregada(*row)
            detalleEntrega.append(entrega.to_dict())


        if not detalleEntrega:
            return None
        else:
            return detalleEntrega


    except Exception as e:
        raise Exception(f"Error al obtener Detalle de la Entrega: {str(e)}")


    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
