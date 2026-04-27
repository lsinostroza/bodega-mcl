from config.connSQL import get_connectionSQL
from models.ultimolpn_model import UltimoLPN

# (Este es tu método actual que trae la Entrega)

def get_ultimolpn():
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """ SELECT max(numlpn) UltimoLPN FROM SAP.dbo.LPNCrossDocking """
        
        cursor.execute(query)
        rows = cursor.fetchall()

        ultimoslpn = []
        for row in rows:
            ultimolpn = UltimoLPN(*row)
            ultimoslpn.append(ultimolpn.to_dict())

        cursor.close()
        conn.close()

        if not ultimoslpn:
            return None
        else:
            return ultimoslpn


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")


