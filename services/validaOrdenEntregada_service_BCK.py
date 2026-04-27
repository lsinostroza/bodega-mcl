from config.conn import get_connection
from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

def get_validaOrdenEntregada(orden):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        # 1) Validar si la orden ya existe
        check_query = """
            SELECT COUNT(*) 
            FROM SAP.dbo.OrdenesEntregadas
            WHERE OrdenVenta = ?
        """
        cursor.execute(check_query, (orden,))
        existe = cursor.fetchone()[0]

        if existe > 0:
            logger.info(f"Orden {orden} ya existe en OrdenesEntregadas.")
            return {"OrdenVenta": orden, "estado": "duplicado", "detalle": "La orden ya existe, no se insertó."}

        # 2) Insertar si NO existe
        insert_query = """
            INSERT INTO SAP.dbo.OrdenesEntregadas 
            Select DocEntry,OrdenVenta,CardCode,CardFName,CardName,NumAtCard,FechaOrden,TipoProducto,ItemSolicitado,DescripcionSolicitado
            ,QtySolicitado,ItemPickeado,DescripcionPickeado,QtyPickeado,Local,Tienda,SKU,CantidadFinal,Embalaje,NumLPN,Despacho,EAN13 
            from SAPHANA.."CLPRDMAKITA"."MCL_vOrdenesEntregadas" 
            Where OrdenVenta = ? 
        """
        
        cursor.execute(insert_query, (orden,))
        conn.commit()

        logger.info(f"Orden Venta {orden} ingresada para validación.")

        return {"OrdenVenta": orden, "estado": "OK", "detalle": "Orden registrada exitosamente."}

    except Exception as e:
        raise Exception(f"Error al cargar validación de Entrega: {str(e)}")

    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass
