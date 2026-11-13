from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger()

def crud_nuevo_transporte(accion, nombre, codigo, patente, destino, zona):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        if accion=="Conductor":

            query_check = """SELECT COUNT(*) FROM sap.dbo.ConductorTransporte WHERE Runconductor = ?"""
            cursor.execute(query_check, (codigo,))
            count = cursor.fetchone()[0]

            if count > 0:
                logger.info(f"El conductor con RUN {codigo} ya existe en la base de datos.")
                return {"mensaje": f"El conductor con RUN {codigo} ya existe en la base de datos."}
            else:
                query = """INSERT INTO sap.dbo.ConductorTransporte (Runconductor, Nombre)
                    values (?, ?)"""

            cursor.execute(query, (codigo, nombre))
            conn.commit()

            logger.info(f"Conductor con RUN {codigo} y nombre {nombre} insertado correctamente.")
            return {"mensaje": f"Conductor con RUN {codigo} y nombre {nombre} insertado correctamente."}

            
        elif accion=="Patente":

            query_check = """SELECT COUNT(*) FROM sap.dbo.PatenteTransporte WHERE Patente = ?"""
            cursor.execute(query_check, (patente,))
            count = cursor.fetchone()[0]

            if count > 0:
                logger.info(f"La patente {patente} ya existe en la base de datos.")
                return {"mensaje": f"La patente {patente} ya existe en la base de datos."}
            else:
                query = """INSERT INTO sap.dbo.PatenteTransporte (Patente)
                    values (?)"""
                cursor.execute(query, (patente,))
                conn.commit()

                logger.info(f"Patente {patente} insertada correctamente.")
                return {"mensaje": f"Patente {patente} insertada correctamente."}

        elif accion=="Destino":

            query_check = """SELECT COUNT(*) FROM sap.dbo.DestinoTransporte WHERE Destino = ?"""
            cursor.execute(query_check, (destino,))
            count = cursor.fetchone()[0]

            if count > 0:
                logger.info(f"El destino {destino} ya existe en la base de datos.")
                return {"mensaje": f"El destino {destino} ya existe en la base de datos."}
            else:
                query = """INSERT INTO sap.dbo.DestinoTransporte (Destino)
                    values (?)"""
                cursor.execute(query, (destino,))
                conn.commit()
                
                logger.info(f"Destino {destino} insertado correctamente.")
                return {"mensaje": f"Destino {destino} insertado correctamente."}


        elif accion=="Reparto":
            query_check = """SELECT COUNT(*) FROM sap.dbo.ZonaRepartoTransporte WHERE ZonaReparto = ?"""
            cursor.execute(query_check, (zona,))
            count = cursor.fetchone()[0]

            if count > 0:
                logger.info(f"La zona de reparto {zona} ya existe en la base de datos.")
                return {"mensaje": f"La zona de reparto {zona} ya existe en la base de datos."}
            else:
                query = """INSERT INTO sap.dbo.ZonaRepartoTransporte (ZonaReparto)
                    values (?)"""
                cursor.execute(query, (zona,))
                conn.commit()

                logger.info(f"Zona de reparto {zona} insertada correctamente.")
                return {"mensaje": f"Zona de reparto {zona} insertada correctamente."}

        else:

            logger.error(f"Acción no válida: {accion}")
            return {"mensaje": f"Acción no válida: {accion}"}

    
    except Exception as e:
        logger.error(f"Error al insertar nuevo transporte: {e}")
        if conn:
            conn.rollback()
        raise e
    
    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()