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
        item_code = data.get('ItemCode')
        tipo_embalaje = data.get('TipoEmbalaje')
        master_carton = data.get('MasterCarton')
        largo_mc = data.get('LargoMC')
        ancho_mc = data.get('AnchoMC')
        alto_mc = data.get('AltoMC')
        #mcxunidad = data.get('MCxUnidad')
        largo_uncm = data.get('LargoUNCM')
        ancho_uncm = data.get('AnchoUNCM')
        alto_uncm = data.get('AltoUNCM')
        peso_cajaunkg = data.get('PesoCajaUNKg')
        tipo_embalaje_un = data.get('TipoEmbalajeUN')
        peso_caja_master = data.get('PesoCajaMaster')
        peso_inner_pack = data.get('PesoInnerPack')
        peso_manual = data.get('PesoManual')
        peso_cubre_maletin = data.get('PesoCubreMaletin')
        codigo_barra = data.get('CodigoBarra')
        unidadxpallet = data.get('UnidadxPallet')
        voltaje = data.get('Voltaje')
        # codigo_fabrica = data.get('CodigoFabrica')

        # if not itemcode or not imagen_bin or not tipo:
        #     return jsonify({"error": "Faltan parámetros requeridos: itemcode, imagen_bin, tipo"}), 400

        resultado = actualiza_dimensiones_producto(item_code, tipo_embalaje, master_carton, largo_mc, ancho_mc, alto_mc, largo_uncm, ancho_uncm, alto_uncm, peso_cajaunkg, tipo_embalaje_un, peso_caja_master, peso_inner_pack, peso_manual, peso_cubre_maletin, codigo_barra, unidadxpallet, voltaje)
        logger.info(f"Envio parametros: {item_code}, {tipo_embalaje}, {master_carton}, {largo_mc}, {ancho_mc}, {alto_mc}, {largo_uncm}, {ancho_uncm}, {alto_uncm}, {peso_cajaunkg}, {tipo_embalaje_un}, {peso_caja_master}, {peso_inner_pack}, {peso_manual}, {peso_cubre_maletin}, {codigo_barra}, {unidadxpallet}, {voltaje}")


        if resultado == "False":
            logger.error(f"Error al actualizar dimensiones del producto {item_code}")
            return jsonify({"error": f"Error al actualizar dimensiones del producto {item_code}"}), 500
        else:
            logger.info(f"Dimensiones del producto {item_code} actualizadas correctamente")
            return jsonify({"message": f"Dimensiones del producto {item_code} actualizadas correctamente"}), 200
        
        
    except Exception as e:
        logger.error(f"Error al actualizar dimensiones del producto {item_code}: {e}")
        return jsonify({"error": str(e)}), 500

