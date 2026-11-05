from config.conn import get_connection
from models.conductorDespacho_model import ConductorDespachoModel

def get_patente_despacho():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                    Select T1."IndexID", t1."FldValue", t1."Descr" 
                    From "CLPRDMAKITA"."CUFD" T0
                    LEFT JOIN "CLPRDMAKITA"."UFD1" T1 on t1."FieldID"=t0."FieldID" and t1."TableID"=t0."TableID"
                    Where t0."TableID"='ODLN' and t0."AliasID" = 'NXPatente' 

                """

        cursor.execute(query)
        rows = cursor.fetchall()

        patentes_despacho = []
        for row in rows:
            patente_despacho = ConductorDespachoModel(*row)
            patentes_despacho.append(patente_despacho.to_dict())

        cursor.close()
        conn.close()

        if not patentes_despacho:
            return None
        else:
            return patentes_despacho

    except Exception as e:
        raise Exception(f"Error al obtener las patentes de despacho: {str(e)}")
    