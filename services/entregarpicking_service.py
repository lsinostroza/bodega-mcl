from config.conn import get_connection
from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

def actualizar_entregas(entregas):
    resultados = []
    errores = []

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

                else:

                    comuna_dest = buscar_comunas_conductor(doc_entry)

                    query_dest = """ Select distinct RUNConductor, Nombre, Patente from SAP.dbo.ConductorEntregas where Destino = ? """
                    cursorSQL.execute(query_dest,(comuna_dest))
                    
                    rows = cursorSQL.fetchall()
                    
                    for r in rows:
                        run_conductor = getattr(r, 'RUNConductor', '')
                        chofer = getattr(r, 'Nombre','')
                        vehiculo = getattr(r, 'Patente','')


                    query = f"""UPDATE "CLPRDMAKITA"."ODLN" 
                            SET "U_GeneraDTE" = 'OK', "U_NXPatente" = {vehiculo}, "U_NXNomCho" = {chofer}, "U_NXRutCho" = {run_conductor} 
                            WHERE "DocEntry" = {doc_entry}
                            
                        """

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


def buscar_comunas_conductor(doc_entry):

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query="""
                Select Distinct t0."DocEntry", t0."DocNum", t0."CardCode", t2."CardFName", t1."CityS" as "Ciudad", t1."CountyS" as "Comuna"  
                From "CLPRDMAKITA"."ODLN" T0
                LEFT JOIN "CLPRDMAKITA"."DLN12" T1 on t1."DocEntry" = t0."DocEntry"
                LEFT JOIN "CLPRDMAKITA"."OCRD" T2 on t2."CardCode" = t0."CardCode"
                WHERE t0."DocNum" = ?
            """

        cursor.execute(query,(doc_entry))
        rows = cursor.fetchall()
        
        # obtener resultado del query y retornar comuna y ciudad para consultar el conductor y patente del conductor
        comunas = []

        for comuna_despacho in rows:
            comunas.append({"Comuna": str(comuna_despacho).strip()})
        
        return comunas

    except Exception as e:
        logger.error(f"Datos conductor no encontrado")
        return {"error": str(e)}

    finally:
        if cursor:
            try: cursor.close()
            except: pass
        if conn:
            try: conn.close()
            except: pass
