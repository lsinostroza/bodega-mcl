from flask import Blueprint, redirect, request, jsonify
from utils.importar import importar_excel_a_sql
import os
import uuid

import_bp = Blueprint('import', __name__)

@import_bp.route('/entrega/importar', methods=['POST'])
def importar_entrega():
    archivo = request.files.get('uploadedFile')
    ordenventa = request.form.get('code')

    if not archivo.filename.endswith('.xlsx'):
        return jsonify({"error": "Solo se permiten archivos .xlsx"}), 400


    if not archivo:
        return jsonify({"error": "Archivo no proporcionado"}), 400

    
    nombre_seguro = f"{uuid.uuid4()}_{archivo.filename}"
    ruta_guardado = os.path.join('uploads', nombre_seguro)

    os.makedirs('uploads', exist_ok=True)
    archivo.save(ruta_guardado)

    try:
        importar_excel_a_sql(ruta_guardado)
        # return jsonify({"message": "Datos importados correctamente"}), 200
        url= f"http://intranet.makita.cl/?p=363&code={ordenventa}"
        return redirect(url)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
