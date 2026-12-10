from config.connSQL import get_connectionSQL    
from models.patenteDespacho_model import PatenteDespachoModel

def get_patente_despacho():
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """ Select Id, Patente from patentetransporte """

        cursor.execute(query)
        rows = cursor.fetchall()

        patentes_despacho = []
        for row in rows:
            patente_despacho = PatenteDespachoModel(*row)
            patentes_despacho.append(patente_despacho.to_dict())

        cursor.close()
        conn.close()

        if not patentes_despacho:
            return None
        else:
            return patentes_despacho

    except Exception as e:
        raise Exception(f"Error al obtener las patentes de despacho: {str(e)}")
    