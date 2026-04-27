import pandas as pd
from sqlalchemy import create_engine, text
from config.conn import get_connection  # Tu conexión a HANA
from config.connSQL import get_connectionSQL # Tu conexión a SQL Server
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

def get_validaOrdenEntregada(orden):
    conn_hana = None
    conn_sql = None
    
    try:
        # 1) Conexiones
        conn_hana = get_connection()
        conn_sql = get_connectionSQL()
        
        # --- PASO A: VALIDAR EXISTENCIA EN SQL SERVER ---
        cursor_sql = conn_sql.cursor()
        check_query = "SELECT COUNT(*) FROM SAP.dbo.OrdenesEntregadas WHERE OrdenVenta = ? "
        cursor_sql.execute(check_query, (orden,))
        existe = cursor_sql.fetchone()[0]

        if existe > 0:
            logger.info(f"Orden {orden} ya existe en SQL Server.")
            return {"OrdenVenta": orden, "estado": "duplicado", "detalle": "La orden ya existe."}

        # --- PASO B: EXTRAER DE HANA A DATAFRAME ---
        # Usamos tu conexión de HANA directamente con Pandas
        hana_query = f"""
            SELECT 
                DocEntry, OrdenVenta, CardCode, CardFName, CardName, NumAtCard, 
                FechaOrden, TipoProducto, ItemSolicitado, DescripcionSolicitado,
                QtySolicitado, ItemPickeado, DescripcionPickeado, QtyPickeado, 
                Local, Tienda, SKU, CantidadFinal, Embalaje, NumLPN, Despacho, EAN13
            FROM "CLPRDMAKITA"."MCL_vOrdenesEntregadas"
            WHERE OrdenVenta = '{orden}'
        """
        
        df = pd.read_sql(hana_query, conn_hana)

        if df.empty:
            logger.warning(f"Orden {orden} no encontrada en SAP HANA.")
            return {"OrdenVenta": orden, "estado": "error", "detalle": "No se encontraron datos en origen."}

        # --- PASO C: INYECTAR EN SQL SERVER ---
        # Para usar df.to_sql de forma óptima, necesitamos un engine de SQLAlchemy.
        # Si get_connectionSQL devuelve un objeto pyodbc, podemos crear un engine rápido:

        engine_sql = create_engine("mssql+pyodbc://", creator=get_connectionSQL)

        # Insertamos el DataFrame. 
        # index=False evita que se intente insertar el índice de pandas.
        # El ID de la tabla SQL (Identity) se generará solo si no está en el DF.
        df.to_sql(
            name='OrdenesEntregadas', 
            con=engine_sql, 
            schema='dbo', 
            if_exists='append', 
            index=False,
            method='multi', # Optimiza la inserción masiva
            chunksize=1000
        )

        logger.info(f"Orden Venta {orden} procesada exitosamente con DataFrame.")
        return {"OrdenVenta": orden, "estado": "OK", "detalle": "Orden registrada exitosamente."}

    except Exception as e:
        logger.error(f"Error en el servicio: {str(e)}")
        raise Exception(f"Error al procesar la integración: {str(e)}")

    finally:
        # Cerramos conexiones de forma segura
        if conn_hana: conn_hana.close()
        if conn_sql: conn_sql.close()