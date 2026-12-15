from flask import Blueprint, request, jsonify
from services.logisticaDimension_service import actualiza_dimensiones_producto
from utils.logger import configurar_logger

logger = configurar_logger(__name__)

actualiza_dimension_producto_bp = Blueprint('actualiza_dimension_producto', __name__)

@actualiza_dimension_producto_bp.route('/actualizar-dimensiones', methods=['PATCH'])
def actualizar_dimension_producto():

    logger.info("Iniciando actualización de dimensiones del producto")

    try:
        data = request.get_json()
        item_code = data.get('ItemCode').strip() if data.get('ItemCode') else None
        tipo_embalaje = data.get('TipoEmbalaje').strip() if data.get('TipoEmbalaje') else None
        master_carton = data.get('MasterCarton').strip() if data.get('MasterCarton') else None
        largo_mc = data.get('LargoMC').strip() if data.get('LargoMC') else None
        ancho_mc = data.get('AnchoMC').strip() if data.get('AnchoMC') else None
        alto_mc = data.get('AltoMC').strip() if data.get('AltoMC') else None
        #mcxunidad = data.get('MCxUnidad')
        largo_uncm = data.get('LargoUNCM').strip() if data.get('LargoUNCM') else None
        ancho_uncm = data.get('AnchoUNCM').strip() if data.get('AnchoUNCM') else None
        alto_uncm = data.get('AltoUNCM').strip() if data.get('AltoUNCM') else None
        peso_cajaunkg = data.get('PesoCajaUNKg').strip() if data.get('PesoCajaUNKg') else None
        tipo_embalaje_un = data.get('TipoEmbalajeUN').strip() if data.get('TipoEmbalajeUN') else None
        peso_caja_master = data.get('PesoCajaMaster').strip() if data.get('PesoCajaMaster') else None
        peso_inner_pack = data.get('PesoInnerPack').strip() if data.get('PesoInnerPack') else None
        peso_manual = data.get('PesoManual').strip() if data.get('PesoManual') else None
        peso_cubre_maletin = data.get('PesoCubreMaletin').strip() if data.get('PesoCubreMaletin') else None
        codigo_barra = data.get('CodigoBarra').strip() if data.get('CodigoBarra') else None
        unidadxpallet = data.get('UnidadxPallet').strip() if data.get('UnidadxPallet') else None
        voltaje = data.get('Voltaje').strip() if data.get('Voltaje') else None
        # codigo_fabrica = data.get('CodigoFabrica')

        # if not itemcode or not imagen_bin or not tipo:
        #     return jsonify({"error": "Faltan parámetros requeridos: itemcode, imagen_bin, tipo"}), 400

        resultado = actualiza_dimensiones_producto(item_code, tipo_embalaje, master_carton, largo_mc, ancho_mc, alto_mc, largo_uncm, ancho_uncm, alto_uncm, peso_cajaunkg, tipo_embalaje_un, peso_caja_master, peso_inner_pack, peso_manual, peso_cubre_maletin, codigo_barra, unidadxpallet, voltaje)

        if resultado == "False":
            logger.error(f"Error al actualizar dimensiones del producto {item_code}")
            return jsonify({"error": f"Error al actualizar dimensiones del producto {item_code}"}), 500
        else:
            logger.info(f"Dimensiones del producto {item_code} actualizadas correctamente")
            return jsonify({"message": f"Dimensiones del producto {item_code} actualizadas correctamente"}), 200
        
        
    except Exception as e:
        logger.error(f"Error al actualizar dimensiones del producto {item_code}: {e}")
        return jsonify({"error": str(e)}), 500

