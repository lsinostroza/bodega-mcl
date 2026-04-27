
from config.connSQL import get_connectionSQL

def validar_revision_items(orden, items):
    """
    items = [ {"itemcode": "HM0810T", "qty_revisada": 10}, ... ]
    Valida por item:
        - Agrupa en SQL por ItemSolicitado
        - Calcula sum(QtySolicitado) y sum(QtyPickeado)
        - tope = min(sumSolicitado, sumPickeado)
        - compara qty_revisada vs tope
    """
    # Normaliza lista de códigos
    codigos = [str(it.get("itemcode")).strip() for it in items if it.get("itemcode")]
    if not codigos:
        return []

    # Diccionario de revisados
    revisado_map = {str(it["itemcode"]).strip(): float(it.get("qty_revisada", 0)) for it in items}

    conn = None
    cursor = None
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        # Consulta agrupada por ItemSolicitado
        # (Ajusta el nombre exacto de la tabla y columnas según tu BD)
        query = f"""
            SELECT 
                ItemSolicitado,
                SUM(CAST(QtySolicitado AS FLOAT)) AS SumSolicitado,
                SUM(CAST(QtyPickeado AS FLOAT))  AS SumPickeado
            FROM Sap.dbo.OrdenesEntregadas
            WHERE OrdenVenta = ? 
              AND ItemSolicitado IN ({','.join('?' * len(codigos))})
              AND TipoProducto NOT IN ('SERVICIOS')
            GROUP BY ItemSolicitado
        """
        params = [orden] + codigos
        cursor.execute(query, params)

        rows = cursor.fetchall()
        # Construye mapa de totales desde DB
        totales = {}
        for row in rows:
            itemSol, sumSol, sumPick = row[0], float(row[1] or 0), float(row[2] or 0)
            totales[itemSol] = {
                "sumSolicitado": sumSol,
                "sumPickeado":   sumPick,
                "tope": min(sumSol, sumPick)
            }

        resultados = []
        for code in codigos:
            db = totales.get(code, {"sumSolicitado": 0, "sumPickeado": 0, "tope": 0})
            revisado = float(revisado_map.get(code, 0))
            tope     = float(db["tope"])
            pendiente= max(0, tope - revisado)

            if tope == 0:
                status = "ERROR"
                msg = "Item no tiene cantidades en solicitado/pickeado o no pertenece a la orden."
            elif revisado < 0:
                status = "ERROR"
                msg = "Cantidad revisada inválida."
            elif revisado > tope:
                status = "ERROR"
                msg = f"Revisado ({revisado}) excede tope permitido ({tope})."
            elif revisado < tope:
                status = "PENDIENTE"
                msg = f"Pendiente {pendiente} unidad(es)."
            else:
                status = "OK"
                msg = "Validación correcta."

            resultados.append({
                "itemcode": code,
                "solicitado": db["sumSolicitado"],
                "pickeado": db["sumPickeado"],
                "tope": tope,
                "revisado": revisado,
                "pendiente": pendiente,
                "status": status,
                "message": msg
            })

        return resultados

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()
