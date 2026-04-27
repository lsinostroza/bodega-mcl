
from flask import Blueprint, request, jsonify
from services.itemEntregado_service import get_itemEntregado

itementregado_bp = Blueprint('itementregado_bp', __name__)

@itementregado_bp.route('/item-entregado', methods=['GET'])
def item_entregado():
    try:
        orden = request.args.get('orden')
        itemcode = request.args.get('itemcode')

        if not orden or not itemcode:
            return jsonify({
                "status": "error",
                "message": "Debe enviar 'orden' y 'itemcode' como parámetros."
            }), 400

        resultado = get_itemEntregado(orden, itemcode)
        return jsonify(resultado), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
