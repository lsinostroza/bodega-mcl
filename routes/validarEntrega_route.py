from flask import Blueprint, request, jsonify
from services.validaOrdenEntregada_service_BCK import get_validaOrdenEntregada

validarEntrega_bp = Blueprint('validarEntrega_bp', __name__)

@validarEntrega_bp.route('/validarentrega/<string:orden>', methods=['GET'])
def validarEntrega(orden):

    try:
        resultado = get_validaOrdenEntregada(orden)

        return jsonify(resultado), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
