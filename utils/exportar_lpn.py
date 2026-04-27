import pandas as pd
import os
from datetime import datetime

def exportar_numeroslpn_excel(entregas, nombre_base='numeroslpn'):
    # Crear carpeta si no existe
    carpeta = os.path.join(os.getcwd(), 'exports')
    os.makedirs(carpeta, exist_ok=True)

    # Crear nombre con timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    nombre_archivo = f"{nombre_base}_{timestamp}.xlsx"
    ruta_archivo = os.path.join(carpeta, nombre_archivo)

    # Convertir y guardar
    df = pd.DataFrame(entregas)
    df.to_excel(ruta_archivo, index=False)

    return ruta_archivo

