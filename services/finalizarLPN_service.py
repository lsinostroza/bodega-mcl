from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger()

def finalizar_LPN(doc_num):
    conn = None
    cursor = None
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """
            UPDATE SAP.dbo.LPNCrossDocking 
            SET CheckLPN = 'C', FechaRegistro = GETDATE(), Observacion = 'LPN Cerrado' 
            WHERE OrdenVenta = ?  
        """
        cursor.execute(query, (doc_num,))
        
        # Validar que realmente existiera la OV antes de enviar el correo
        if cursor.rowcount == 0:
            logger.warning(f"No se encontró registro para actualizar en OV: {doc_num}")
            return None

        conn.commit()
        
#        logger.info(f"LPN cerrado y enviando correo para OV: {doc_num}")
        ok_correo = enviar_correo_finalizado(doc_num)
        
        return f"LPN cerrado y correo enviado para OV: {doc_num} | {ok_correo}"

    except Exception as e:
        if conn:
            conn.rollback()
        logger.error(f"Error en finalizar_LPN para OV {doc_num}: {e}", exc_info=True)
        raise

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def enviar_correo_finalizado(doc_num):
    conn = None
    cursor = None
    try:
        # logger.info(f"Llegué al correo {doc_num}")

        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = "EXEC SAP.dbo.SP_FinalizaLPNSAPB1 @DocNum = ?"
        cursor.execute(query, (doc_num,))
        
        # Leer antes del commit (requiere SET NOCOUNT ON en el SP si hace INSERT/UPDATE internos)
        respuesta = cursor.fetchall()
        conn.commit()

        # Validación segura dependiendo de si el SP retorna filas o un código numérico
        if respuesta and respuesta[0][0] > 0:
            logger.info(f"OK Correo Enviado para OV: {doc_num}")
            return f"OK Correo Enviado para OV: {doc_num}"
        
        logger.warning(f"El SP no retornó confirmación positiva para OV: {doc_num}")
        return "Sin confirmación de envío"

    except Exception as e:
        if conn:
            conn.rollback()
        logger.error(f"Error en enviar_correo_finalizado para OV {doc_num}: {e}", exc_info=True)
        raise Exception(f"Error al finalizar el cierre de LPN: {str(e)}") from e

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()