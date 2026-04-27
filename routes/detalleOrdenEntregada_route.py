from flask import Blueprint, send_file, jsonify
from services.detalleOrdenEntregada_service import get_detalleOrdenEntregada


detalleOrdenEntregada_bp = Blueprint("detalleOrdenEntregada_bp", __name__)

@detalleOrdenEntregada_bp.route("/detalle-ordenentregada/<string:docnum>", methods=["GET"])
def listar_ordenentregada(docnum):
    try:
        ordenentregada = get_detalleOrdenEntregada(docnum)
        
        if ordenentregada:
            return jsonify(ordenentregada)
        else:
            return jsonify({"message": "Detalle Orden Entregada no encontrado"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


