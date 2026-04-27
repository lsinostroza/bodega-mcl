from flask import Blueprint, jsonify
from services.invoice_service import get_invoices

invoice_bp = Blueprint("invoice_bp", __name__)

@invoice_bp.route("/facturas", methods=["GET"])
def listar_facturas():
    try:
        facturas = get_invoices()
        return jsonify(facturas)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


