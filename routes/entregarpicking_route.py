from flask import Blueprint, request, jsonify
from services.entregarpicking_service import actualizar_entregas

entregarpicking_bp = Blueprint('entregarpicking_bp', __name__)

@entregarpicking_bp.route('/entregarpicking', methods=['PATCH'])
def entregarpicking():
    data = request.get_json()
    entregas = data.get("Entregas", [])

    if not entregas:
        return jsonify({"error": "Debe proporcionar al menos una entrega con DocEntry y TipoVenta"}), 400

    resultado = actualizar_entregas(entregas)
    return jsonify(resultado)
