from config.connSQL import get_connectionSQL

def actualiza_conductor_despacho(conductor, patente, destino, zonareparto):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        #if not patente: patente = None
        #if not destino: destino = None
        #if not zonareparto: zonareparto = None

        #debe actualziar siempre que exista un cambio o venga algun parametro nuevo, si los campos vienen nulos se debe mantener el valor que ya esta en la base de datos, por lo tanto se debe hacer un update solo si vienen parametros, si no vienen parametros no se hace update y se mantiene el valor que ya esta en la base de datos
        query = """UPDATE sap.dbo.ConductorEntregas 
                    SET patente = COALESCE(?, patente) , destino = COALESCE(?, destino) , zonareparto = COALESCE(?, zonareparto) 
                    WHERE Runconductor = ? 
                """

        cursor.execute(query, (patente, destino, zonareparto, conductor))
        conn.commit()

    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn:
            conn.close()
