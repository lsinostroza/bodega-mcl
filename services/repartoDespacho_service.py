from config.connSQL import get_connectionSQL
from models.repartoDespacho_model import RepartosDespachoModel

def get_zonareparto_despacho():
    try:
        connection = get_connectionSQL()
        cursor = connection.cursor()

        query=""" Select distinct Id, ZonaReparto from sap.dbo.ZonaRepartoTransporte order by 2 """

        # Ejecutar la consulta SQL para obtener los destinos de despacho
        cursor.execute(query)
        repartos = cursor.fetchall()

        repartos_list = []
        for row in repartos:
            reparto = RepartosDespachoModel(*row)
            repartos_list.append(reparto.to_dict())


        # Crear una lista de objetos RepartosDespachoModel a partir de los resultados
        # repartos_list = [RepartosDespachoModel(reparto[0]).to_dict() for reparto in repartos]

        if not repartos_list:
            return None
        else:
            return repartos_list
        

    except Exception as e:
        print(f"Error al obtener los repartos de despacho: {str(e)}")
        return []

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
