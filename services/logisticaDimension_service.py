import logging
import base64
from config.connSQL import get_connectionSQL
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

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
            SELECT t0.TipoProducto, t0.TipoItem, t0.ItemCode, t2.ItemName, t2.CategoriaProducto, t0.MasterItem, t0.TipoEmbalaje, t0.MasterCarton, t0.LargoMC, t0.AnchoMC, t0.AltoMC, t0.MCxUnidad, t0.LargoUNCM, t0.AnchoUNCM, t0.AltoUNCM, t0.PesoCajaUNKg, t0.TipoEmbalajeUN, t0.PesoCajaMaster, t0.PesoInnerPack, t0.PesoManual, t0.PesoCubreMaletin, t0.CodigoBarra, t0.UnidadxPallet
            , case when isnull(CAST(substring(T1.Imagen,1,10) as varchar),'')='' then 'NO' else 'SI' end Foto
            , t0.Voltaje
            , t0.CodigoFabrica,
            T1.Imagen, 
            T1.Tipo 
            FROM SAP.dbo.LogisticaDimension AS T0
            LEFT JOIN sap.dbo.productos AS T2 ON T2.ItemCode = T0.ItemCode
            LEFT JOIN SAP.dbo.ImagenProductos AS T1 ON T1.Nombre = T0.ItemCode
            WHERE T0.ItemCode IN ({placeholders}) OR T0.codigobarra  IN ({placeholders})
        """

        params = codes + codes
        cursor.execute(query, params)

        filas = cursor.fetchall()

        resultado = []
        vistos = set()
        for fila in filas:
            tipo_producto = fila[0]
            tipoitem = fila[1]
            itemcode = fila[2]
            itemname = fila[3]
            categoria = fila[4]
            masteritem = fila[5]
            tipoembalaje = fila[6]
            mastercarton = fila[7]
            largoMC = fila[8]   
            anchoMC = fila[9]
            altoMC = fila[10]
            mcxUnidad = fila[11]
            largoUNCM = fila[12]
            anchoUNCM = fila[13]
            altoUNCM = fila[14]
            pesocajaUNKg = fila[15]
            tipocmbalajeUN = fila[16]
            pesocajamaster = fila[17]
            pesoinnerpack = fila[18]
            pesopanual = fila[19]
            pesocubrepaletin = fila[20]
            codigobarra = fila[21]
            unidadxPallet   = fila[22]
            foto = fila[23]  # SI/NO       
            voltaje = fila[24]
            codigofabrica   = fila[25]
            imagen_bin     = fila[26]
            tipo_raw       = fila[27]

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
                'TipoProducto': tipo_producto or "",
                'TipoItem': tipoitem or "",
                'ItemCode': itemcode or "",
                'ItemName': itemname or "",
                'CategoriaProducto': categoria or "",
                'MasterItem': masteritem or "",
                'TipoEmbalaje': tipoembalaje or "",
                'MasterCarton': mastercarton or "",
                'LargoMC': largoMC or "",
                'AnchoMC': anchoMC or "",
                'AltoMC': altoMC or "",
                'MCxUnidad': mcxUnidad or "",
                'LargoUNCM': largoUNCM or "",
                'AnchoUNCM': anchoUNCM or "",
                'AltoUNCM': altoUNCM or "",
                'PesoCajaUNKg': pesocajaUNKg or "",
                'TipoEmbalajeUN': tipocmbalajeUN or "",
                'PesoCajaMaster': pesocajamaster or "",
                'PesoInnerPack': pesoinnerpack or "",
                'PesoManual': pesopanual or "",
                'PesoCubreMaletin': pesocubrepaletin or "",
                'CodigoBarra': codigobarra or "",
                'UnidadxPallet': unidadxPallet or "",
                'Foto': foto or "",
                'Voltaje': voltaje or "",
                'CodigoFabrica': codigofabrica or "",
                "Imagen": imagen_base64,  # None si no hay
                "Tipo": mime              # ej. 'image/jpeg'
            })

        return resultado

    except Exception as e:
        logger.error(f"Error get_imagenProducto_batch {codes}: {e}")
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



def actualiza_dimensiones_producto(item_code:str , tipo_embalaje:str, master_carton:str, largo_mc, ancho_mc, alto_mc, largo_uncm, ancho_uncm, alto_uncm, peso_cajaunkg, tipo_embalaje_un:str, peso_caja_master, peso_inner_pack, peso_manual, peso_cubre_maletin, codigo_barra:str, unidadxpallet, voltaje:str):

    conn = None
    cursor = None

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        # Verifica si ya existe el registro
        cursor.execute("SELECT COUNT(*) FROM SAP.dbo.LogisticaDimension WHERE ItemCode = ?", (item_code,))
        exists = cursor.fetchone()[0] > 0

        logger.info(f"actualiza_dimensiones_producto: ItemCode={item_code}, exists={exists}")

        resp = False
        if exists:
            # Actualiza

            query="""
                UPDATE SAP.dbo.LogisticaDimension 
                SET TipoEmbalaje = coalesce(?, TipoEmbalaje), MasterCarton = coalesce(?, MasterCarton), 
                LargoMC = coalesce(?, LargoMC), AnchoMC = coalesce(?, AnchoMC), AltoMC = coalesce(?, AltoMC), 
                LargoUNCM = coalesce(?, LargoUNCM), AnchoUNCM = coalesce(?, 
                AnchoUNCM), AltoUNCM = coalesce(?, AltoUNCM), PesoCajaUNKg = coalesce(?, PesoCajaUNKg), 
                TipoEmbalajeUN = coalesce(?, TipoEmbalajeUN), PesoCajaMaster = coalesce(?, PesoCajaMaster), 
                PesoInnerPack = coalesce(?, PesoInnerPack), PesoManual = coalesce(?, PesoManual), 
                PesoCubreMaletin = coalesce(?, PesoCubreMaletin), CodigoBarra = coalesce(?, CodigoBarra), 
                UnidadxPallet = coalesce(?, UnidadxPallet), Voltaje = coalesce(?, Voltaje) 
                WHERE ItemCode = ? 
            """
            logger.info(f"datos recibidos: {item_code}, {tipo_embalaje}, {master_carton}, {largo_mc}, {ancho_mc}, {alto_mc}, {largo_uncm}, {ancho_uncm}, {alto_uncm}, {peso_cajaunkg}, {tipo_embalaje_un}, {peso_caja_master}, {peso_inner_pack}, {peso_manual}, {peso_cubre_maletin}, {codigo_barra}, {unidadxpallet}, {voltaje}")

            cursor.execute(query, (tipo_embalaje, master_carton, largo_mc, ancho_mc, alto_mc, largo_uncm, ancho_uncm, alto_uncm, peso_cajaunkg, tipo_embalaje_un, peso_caja_master, peso_inner_pack, peso_manual, peso_cubre_maletin, codigo_barra, unidadxpallet, voltaje, item_code))
            conn.commit()

        #logger con info del query y los parámetros
            logger.info(f"actualiza_dimensiones_producto: Query ejecutado: {query}")
            logger.info(f"actualiza_dimensiones_producto: Parámetros: {args}")

        logger.info(f"Dimensiones del producto {item_code} actualizadas correctamente")

        # else:
        #     # Inserta
        #     cursor.execute(
        #         "INSERT INTO SAP.dbo.ImagenProductos (Nombre, Imagen, Tipo) VALUES (?, ?, ?)",
        #         (itemcode, imagen_bin, tipo)
        #     )

        resp = True
        # conn.commit()

        return f"{resp}"

    except Exception as e:
        logging.error(f"Error actualiza_dimensiones_producto {item_code}: {e}")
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