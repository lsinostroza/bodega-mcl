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
                    

                    actualizado_alguno = False
                    for comuna_dest in comunas:

                        query_dest1 = """Select distinct RUNConductor, Nombre, Patente from SAP.dbo.ConductorEntregas where Destino = ? and activo='S' """ 

                        cursorSQL.execute(query_dest1, (comuna_dest,))
                        rows = cursorSQL.fetchall()

                        if rows is None or len(rows) == 0:
                            query_dest1 = """Select distinct RUNConductor, Nombre, Patente from SAP.dbo.ConductorEntregas where Destino = 'Despacho CD MCC' and activo='S' """ 

                            cursorSQL.execute(query_dest1)
                            rows = cursorSQL.fetchall()

                        
                        for r in rows:
                            run_conductor = getattr(r, 'RUNConductor', r[0] if len(r) > 0 else '')
                            chofer = getattr(r, 'Nombre', r[1] if len(r) > 1 else '')
                            vehiculo = getattr(r, 'Patente', r[2] if len(r) > 2 else '')

                            # Escapar comillas simples por seguridad básica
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


                    if actualizado_alguno:
                        resultados.append({"DocEntry": doc_entry, "TipoVenta": tipo_venta, "status": "OK"})
                        logger.info(f"DocEntry {doc_entry} actualizado correctamente con datos de SQL Server.")
                            # Registrar log de entrega
                        guardar_log_entrega(doc_entry, tipo_venta, "OK", f"DocEntry {doc_entry} actualizado.")

                    else:
                        raise ValueError(f"No se Actualizo el registro para el DocEntry {doc_entry}")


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
    """Busca las comunas de despacho (CountyS) o Ciudad (CityS) asociadas a un DocEntry en HANA."""
    try:
        query = """
                SELECT DISTINCT case when ifnull(T1."CountyS",'')='' then T1."CityS" else T1."CountyS" end as "Destino"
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
        
        logger.info(f"Comunas encontradas para DocEntry {doc_entry}: {comunas}")
        return comunas

    except Exception as e:
        logger.error(f"Error al buscar comunas para DocEntry {doc_entry}: {e}")
        return []
        


def guardar_log_entrega(doc_entry, tipo_venta, status, mensaje):
    """Guarda un registro de log en la tabla de logs de entregas."""

    try:
        connSQL = get_connectionSQL()
        cursorSQL = connSQL.cursor()

        query_check = """SELECT COUNT(*) FROM dbo.LogEntregas WHERE DocEntry = ? """
        cursorSQL.execute(query_check, (doc_entry,))
        log_exists = cursorSQL.fetchone()[0] > 0

        if not log_exists:
            query_log = """INSERT INTO dbo.LogEntregas (DocEntry,TipoVenta,GeneraDTE,FechaRegistro) 
                           VALUES (?, ?, ?, getdate() )"""
    
            cursorSQL.execute(query_log, (doc_entry, tipo_venta, status,))

        else:
            query_log = """UPDATE dbo.LogEntregas 
                           SET TipoVenta = ?, GeneraDTE = ?, FechaRegistro = getdate() 
                           WHERE DocEntry = ?"""
            cursorSQL.execute(query_log, (tipo_venta, status, doc_entry))

        connSQL.commit()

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

