from config.conn import get_connection
from models.conductorDespacho_model import ConductorDespachoModel

def get_conductor_despacho():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                    Select T1."IndexID", t1."FldValue", t1."Descr" 
                    From "CLPRDMAKITA"."CUFD" T0
                    LEFT JOIN "CLPRDMAKITA"."UFD1" T1 on t1."FieldID"=t0."FieldID" and t1."TableID"=t0."TableID"
                    Where t0."TableID"='ODLN' and t0."AliasID" = 'NXRutCho' 

                """

        cursor.execute(query)
        rows = cursor.fetchall()

        conductores_despacho = []
        for row in rows:
            conductor_despacho = ConductorDespachoModel(*row)
            conductores_despacho.append(conductor_despacho.to_dict())

        cursor.close()
        conn.close()

        if not conductores_despacho:
            return None
        else:
            return conductores_despacho

    except Exception as e:
        raise Exception(f"Error al obtener los conductores de despacho: {str(e)}")
    