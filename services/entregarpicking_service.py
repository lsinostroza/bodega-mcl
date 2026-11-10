from config.conn import get_connection
from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

def actualizar_entregas(entregas):
    resultados = []
    errores = []

    conn = None
    connSQL = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        connSQL = get_connectionSQL()
        cursorSQL = connSQL.cursor()

        for entrega in entregas:
            doc_entry = entrega.get("DocEntry")
            tipo_venta = entrega.get("TipoVenta", "").strip()

            try:
                if tipo_venta == "TRASLADOS":
                    query = f"""UPDATE "CLPRDMAKITA"."OWTR" SET "U_GeneraDTE" = 'OK' WHERE "DocEntry" = {doc_entry}"""
                    cursor.execute(query)
                    
                    resultados.append({"DocEntry": doc_entry, "TipoVenta": tipo_venta, "status": "OK"})
                    logger.info(f"DocEntry {doc_entry} (TRASLADOS) actualizado correctamente.")
                
                else:
                    # 1. Buscar comunas en HANA para este DocEntry
                    comunas = buscar_comunas_conductor(cursor, doc_entry)
                    
                    if not comunas:
                        comunas = "Despacho CD MCC"
                        raise ValueError(f"No se encontraron comunas/destinos para el DocEntry {doc_entry}")

                    # 2. Consultar conductores en SQL Server por cada comuna encontrada

                    logger.info(f"DocEntry {doc_entry} con despacho comuna {comunas}.")

                    actualizado_alguno = False
                    for comuna_dest in comunas:

                        query_dest = """Select distinct RUNConductor, Nombre, Patente from SAP.dbo.ConductorEntregas where Destino = ?"""
                        cursorSQL.execute(query_dest, (comuna_dest,))
                        rows = cursorSQL.fetchall()
                        
                        for r in rows:
                            # Dependiendo del conector, se accede por índice o atributo. Usamos índice o getattr seguro.
                            
                            run_conductor = getattr(r, 'RUNConductor', r[0] if len(r) > 0 else '')
                            chofer = getattr(r, 'Nombre', r[1] if len(r) > 1 else '')
                            vehiculo = getattr(r, 'Patente', r[2] if len(r) > 2 else '')

                            # Escapar comillas simples por seguridad básica si hay nombres con apóstrofes (ej. O'Higgins)
                            chofer_escaped = str(chofer).replace("'", "''")
                            vehiculo_escaped = str(vehiculo).replace("'", "''")
                            run_escaped = str(run_conductor).replace("'", "''")


                            query = f"""UPDATE "CLPRDMAKITA"."ODLN" 
                                        SET "U_GeneraDTE" = 'OK', 
                                            "U_NXPatente" = '{vehiculo_escaped}', 
                                            "U_NXNomCho" = '{chofer_escaped}', 
                                            "U_NXRutCho" = '{run_escaped}' 
                                        WHERE "DocEntry" = {doc_entry}"""
                            
                            cursor.execute(query)
                            actualizado_alguno = True

                            #una vez que se actauliza, debe insertar un registro en la tabla de logs de entregas
                            guardar_log_entrega(doc_entry, tipo_venta, "OK", f"DocEntry {doc_entry} actualizado.")

                    if actualizado_alguno:
                        resultados.append({"DocEntry": doc_entry, "TipoVenta": tipo_venta, "status": "OK"})
                        logger.info(f"DocEntry {doc_entry} actualizado correctamente con datos de SQL Server.")

                    else:
                        raise ValueError(f"No se encontró conductor en SQL Server para las comunas del DocEntry {doc_entry}")

            except Exception as e:
                errores.append({"DocEntry": doc_entry, "TipoVenta": tipo_venta, "error": str(e)})
                logger.error(f"Error al actualizar DocEntry {doc_entry} con TipoVenta '{tipo_venta}': {e}")

        conn.commit()

    except Exception as e:
        logger.error(f"Error general en la conexión o transacción: {e}")
        if conn:
            try: conn.rollback()
            except: pass
        return {"error": str(e)}

    finally:
        if 'cursor' in locals() and cursor:
            try: cursor.close()
            except: pass
        if 'cursorSQL' in locals() and cursorSQL:
            try: cursorSQL.close()
            except: pass

        if conn:
            try: conn.close()
            except: pass
        if connSQL:
            try: connSQL.close()
            except: pass

    return {"actualizados": resultados, "errores": errores}


def buscar_comunas_conductor(cursor, doc_entry):
    """Busca las comunas de despacho (CountyS) asociadas a un DocEntry en HANA."""
    try:
        query = """
                SELECT DISTINCT T1."CountyS"
                FROM "CLPRDMAKITA"."ODLN" T0
                LEFT JOIN "CLPRDMAKITA"."DLN12" T1 ON T1."DocEntry" = T0."DocEntry"
                WHERE T0."DocEntry" = ?
                """

        cursor.execute(query, (doc_entry,))
        rows = cursor.fetchall()
        
        comunas = []
        for row in rows:
            # Extraer el campo CountyS (asumiendo que viene en la primera columna o accediendo por nombre/índice)
            comuna = row[0] if row and row[0] else None
            if comuna:
                comunas.append(str(comuna).strip())
        
        return comunas

    except Exception as e:
        logger.error(f"Error al buscar comunas para DocEntry {doc_entry}: {e}")
        return []
        


def guardar_log_entrega(doc_entry, tipo_venta, status, mensaje):
    """Guarda un registro de log en la tabla de logs de entregas."""

    try:
        connSQL = get_connectionSQL()
        cursorSQL = connSQL.cursor()

        query_log = """INSERT INTO dbo.LogEntregas (DocEntry,TipoVenta,GeneraDTE,FechaRegistro) 
                       VALUES (?, ?, ?, getdate() )"""
        
        cursorSQL.execute(query_log, (doc_entry, tipo_venta, status,))
        connSQL.commit()

        logger.info(f"{query_log}, ({doc_entry}, {tipo_venta}, {status})")
        logger.info(f"Log guardado para DocEntry {doc_entry} con status '{status}' | {mensaje}.")

    except Exception as e:
        logger.error(f"Error al guardar log para DocEntry {doc_entry}: {e}")        

    finally:
        if 'cursorSQL' in locals() and cursorSQL:
            try: cursorSQL.close()
            except: pass
        if connSQL:
            try: connSQL.close()
            except: pass

