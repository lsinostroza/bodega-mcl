from config.connSQL import get_connectionSQL
from models.destinosDespacho_model import DestinosDespachoModel

def get_destinos_despacho():
    try:
        connection = get_connectionSQL()
        cursor = connection.cursor()

        query=""" Select distinct Destino from sap.dbo.ConductorEntregas where destino is not null order by 1   """

        # Ejecutar la consulta SQL para obtener los destinos de despacho
        cursor.execute(query)
        destinos = cursor.fetchall()

        # Crear una lista de objetos DestinosDespachoModel a partir de los resultados
        destinos_list = [DestinosDespachoModel(destino[0]).to_dict() for destino in destinos]

        return destinos_list

    except Exception as e:
        print(f"Error al obtener los destinos de despacho: {str(e)}")
        return []

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            