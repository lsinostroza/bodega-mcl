from config.connSQL import get_connectionSQL

def actualiza_estatus_conductor_despacho(conductor, estatus):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        if not estatus: estatus = None

        #debe actualizar estado de conductor en tabla sap.dbo.ConductorEntregas
        query = """UPDATE sap.dbo.ConductorEntregas 
                    SET activo = ?
                    WHERE Runconductor = ?
                """

        cursor.execute(query, (estatus, conductor))
        conn.commit()

    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn:
            conn.close()
