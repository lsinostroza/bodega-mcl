import logging
import base64
from config.connSQL import get_connectionSQL

def _ext_to_mime(ext: str) -> str:
    """
    Convierte extensión a MIME. Acepta '.jpg', 'jpg', '.png', 'png', etc.
    Default: image/jpeg.
    """
    if not ext:
        return "image/jpeg"
    e = ext.strip().lower()
    if e.startswith("."):
        e = e[1:]  # quita punto
    mapping = {
        "jpg": "image/jpeg",
        "jpeg": "image/jpeg",
        "png": "image/png",
        "gif": "image/gif",
        "webp": "image/webp",
        "bmp": "image/bmp",
        "tif": "image/tiff",
        "tiff": "image/tiff",
    }
    return mapping.get(e, "image/jpeg")

def get_imagenProducto_batch(itemcodes: list):
    """
    Recibe lista de códigos (pueden ser ItemCode o EAN).
    Devuelve array de dicts: [{TipoProducto, ItemCode, ItemName, CategoriaProducto, Imagen(base64|None), Tipo(mime)}]
    """
    # Normaliza entrada
    if not itemcodes:
        return []

    # Limpia espacios y vacíos
    codes = [str(c).strip() for c in itemcodes if str(c).strip()]
    if not codes:
        return []

    conn = None
    cursor = None

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        # placeholders dinámicos (?, ?, ?)
        placeholders = ",".join(["?"] * len(codes))

        query = f"""
            SELECT
                T0.TipoProducto,
                T0.ItemCode,
                T0.ItemName,
                T0.CategoriaProducto,
                T1.Imagen,           -- varbinary (nullable)
                T1.Tipo              -- extensión como '.jpg' o 'jpg' (ajusta según tu tabla)
            FROM SAP.dbo.productos AS T0
            LEFT JOIN SAP.dbo.ImagenProductos AS T1
                ON T1.Nombre = T0.ItemCode
            WHERE T0.ItemCode IN ({placeholders})
               OR T0.[EAN]   IN ({placeholders})
        """

        params = codes + codes
        cursor.execute(query, params)

        filas = cursor.fetchall()

        resultado = []
        vistos = set()
        for fila in filas:
            tipo_producto = fila[0]
            itemcode       = fila[1]
            itemname       = fila[2]
            categoria      = fila[3]
            imagen_bin     = fila[4]
            tipo_raw       = fila[5]

            # Evita duplicados por ItemCode (opcional)
            if itemcode in vistos:
                continue
            vistos.add(itemcode)

            imagen_base64 = None
            if imagen_bin:
                try:
                    imagen_base64 = base64.b64encode(imagen_bin).decode("ascii")
                except Exception as e:
                    logging.error(f"Error Base64 ItemCode={itemcode}: {e}")

            mime = _ext_to_mime(tipo_raw)

            resultado.append({
                "TipoProducto": tipo_producto or "",
                "ItemCode": itemcode or "",
                "ItemName": itemname or "",
                "CategoriaProducto": categoria or "",
                "Imagen": imagen_base64,  # None si no hay
                "Tipo": mime              # ej. 'image/jpeg'
            })

        return resultado

    except Exception as e:
        logging.error(f"Error get_imagenProducto_batch {codes}: {e}")
        # Propaga para que la ruta gestione 500
        raise

    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass
        try:
            if conn:
                conn.close()
        except Exception:
            pass

