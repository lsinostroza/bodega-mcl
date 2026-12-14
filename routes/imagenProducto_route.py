from flask import Blueprint, Response, abort, jsonify
from utils.logger import logging
#from services.imagenProducto_service import get_imagenProducto_batch
from services.logisticaDimension_service import get_imagenProducto_batch

imagenproducto_bp = Blueprint("imagenproducto_bp", __name__)

@imagenproducto_bp.get("/imagen-producto/<path:codes>")
def imagen_producto_codes(codes):
    try:
        raw = (codes or "").strip()
        if not raw:
            # Tu front espera array vacío para "no encontrado"
            return jsonify([]), 200

        # Soporta: "A", "A,B,C", "A , B , C"
        parts = [p.strip() for p in raw.split(",") if p.strip()]
        # Dedup
        seen = set()
        parts = [p for p in parts if not (p in seen or seen.add(p))]

        if not parts:
            return jsonify([]), 200

        resultados = get_imagenProducto_batch(parts)

        # Siempre array, incluso si vacío
        return jsonify(resultados), 200

    except Exception as e:
        logging.exception(f"Error en /api/imagen-producto/{codes}: {e}")
        return jsonify({"error": "Error interno al consultar imágenes."}), 500
