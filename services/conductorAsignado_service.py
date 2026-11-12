from config.connSQL import get_connectionSQL
from models.conductorAsignado_model import ConductorAsignado

def get_conductores_asignados():
    try:
        connection = get_connectionSQL()
        cursor = connection.cursor()

        query = """
                SELECT Distinct id, RUNConductor, Nombre, case when isnull(Patente,'')='' then '' else Patente end as Patente, 
                case when isnull(Destino,'')='' then '' else Destino end as Destino,
                case when isnull(ZonaReparto,'')='' then '' else ZonaReparto end as ZonaReparto, 
                case when isnull(Activo,'')='' then '' else Activo end as Activo 
                FROM sap.dbo.ConductorEntregas 
                Where Activo = 'S' 
                """

        cursor.execute(query)
        rows = cursor.fetchall()

        conductores_asignados = []
        for row in rows:
            conductor_asignado = ConductorAsignado(
                id=row[0],
                RUNConductor=row[1],
                Nombre=row[2],
                Patente=row[3],
                Destino=row[4],
                ZonaReparto=row[5],
                Activo=row[6]
            )
            conductores_asignados.append(conductor_asignado.to_dict())

        return conductores_asignados

    except Exception as e:
        raise Exception(f"Error al obtener los conductores asignados: {str(e)}")

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()