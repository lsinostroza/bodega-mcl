from config.connSQL import get_connectionSQL
from models.itemEntregado_model import ItemEntregado

def get_itemEntregado(orden, itemcode):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()
        
        query = """ 
            SELECT NumEntrega, OrdenVenta, TipoProducto, ItemSolicitado, QtySolicitado, ItemPickeado, QtyPickeado
            FROM Sap.dbo.OrdenesEntregadas 
            WHERE OrdenVenta = ? 
            AND (ItemPickeado = ? OR ItemSolicitado = ?)
            AND TipoProducto NOT IN ('SERVICIOS')
        """

        cursor.execute(query, (orden, itemcode, itemcode))
        rows = cursor.fetchall()

        if not rows:
            return {
                "status": "error",
                "message": f"ítem {itemcode} no encontrado en la orden {orden}"
            }

        ordenes = []
        for row in rows:
            ordenObj = ItemEntregado(*row)
            data = ordenObj.to_dict()

            # Validación entre item solicitado y pickeado
            if data["ItemSolicitado"] != data["ItemPickeado"]:
                data["validacion"] = "NO COINCIDE"
                data["message"] = (
                    f"El ítem pickeado ({data['ItemPickeado']}) "
                    f"no corresponde al solicitado ({data['ItemSolicitado']})."
                )
            else:
                data["validacion"] = "OK"
                data["message"] = "El ítem pickeado corresponde al solicitado."

            ordenes.append(data)

        return ordenes

    except Exception as e:
        raise Exception(f"Error al obtener Orden Entregada: {str(e)}")

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
