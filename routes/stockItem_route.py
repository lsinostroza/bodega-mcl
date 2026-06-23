from flask import Blueprint, jsonify
from services.stockItem_service import get_stock_items

stockItem_bp = Blueprint('stockItem_bp', __name__)  

@stockItem_bp.route('/stock-items/<item_code>', methods=['GET'])
def get_stock_items_route(item_code):
    try:
        stock_items = get_stock_items(item_code)
        return jsonify(stock_items)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
