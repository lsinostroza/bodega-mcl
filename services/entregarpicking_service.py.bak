from config.conn import get_connection
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

def actualizar_entregas(entregas):
    resultados = []
    errores = []

    try:
        conn = get_connection()
        cursor = conn.cursor()

        for entrega in entregas:
            doc_entry = entrega.get("DocEntry")
            tipo_venta = entrega.get("TipoVenta", "").strip()

            try:
                if tipo_venta == "TRASLADOS":
                    query = f"""UPDATE "CLPRDMAKITA"."OWTR" SET "U_GeneraDTE" = 'OK' WHERE "DocEntry" = {doc_entry}"""

                else:
                    query = f"""UPDATE "CLPRDMAKITA"."ODLN" SET "U_GeneraDTE" = 'OK' WHERE "DocEntry" = {doc_entry}"""

                cursor.execute(query)

                resultados.append({"DocEntry": doc_entry, "TipoVenta": tipo_venta, "status": "OK"})
                logger.info(f"DocEntry {doc_entry} actualizado correctamente con TipoVenta '{tipo_venta}'.")

            except Exception as e:
                errores.append({"DocEntry": doc_entry, "TipoVenta": tipo_venta, "error": str(e)})
                logger.error(f"Error al actualizar DocEntry {doc_entry} con TipoVenta '{tipo_venta}': {e}")

        conn.commit()
        cursor.close()
        conn.close()

    except Exception as e:
        logger.error(f"Error de conexión a SAP HANA: {e}")
        return {"error": str(e)}

    return {"actualizados": resultados, "errores": errores}