from flask import Blueprint, request, jsonify
from services.nuevosTransportes_services import crud_nuevo_transporte

nuevoTransporte_bp = Blueprint('nuevoTransporte', __name__)

@nuevoTransporte_bp.route('/nuevo-transporte', methods=['POST'])
def nuevo_transporte():
    
    data = request.get_json()
    accion = data.get('Accion')
    nombre = data.get('Nombre')
    codigo = data.get('Codigo')
    patente = data.get('Patente')
    destino = data.get('Destino')
    zona = data.get('Zona')

    try:

        # if accion == "Conductor" and (not nombre or not codigo):
        #     return jsonify({"error": "Los campos 'Nombre' y 'RUN' son obligatorios para la acción 'Conductor'."}), 400

        # if accion == "Patente" and not patente:
        #     return jsonify({"error": "El campo 'Patente' es obligatorio para la acción 'Patente'."}), 400   

        # if accion == "Destino" and not destino:
        #     return jsonify({"error": "El campo 'Destino' es obligatorio para la acción 'Destino'."}), 400   
        
        # if accion == "Zona" and not zona:
        #     return jsonify({"error": "El campo 'Zona' es obligatorio para la acción 'Zona'."}), 400


        resultado = crud_nuevo_transporte(accion, nombre, codigo, patente, destino, zona)
        return jsonify(resultado), 200
    
    except Exception as e:

        return jsonify({"error": str(e)}), 500

    
