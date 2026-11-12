from config.connSQL import get_connectionSQL
from models.conductorDespacho_model import ConductorDespachoModel

def get_conductor_despacho():
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """ SELECT Id, RUNConductor, Nombre  FROM sap.dbo.ConductorTransporte order by 1 desc """

        cursor.execute(query)
        rows = cursor.fetchall()

        conductores_despacho = []
        for row in rows:
            conductor_despacho = ConductorDespachoModel(*row)
            conductores_despacho.append(conductor_despacho.to_dict())

        if not conductores_despacho:
            return None
        else:
            return conductores_despacho

    except Exception as e:
        raise Exception(f"Error al obtener los conductores de despacho: {str(e)}")

    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()
