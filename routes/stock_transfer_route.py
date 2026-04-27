from flask import Blueprint, request, jsonify, render_template_string
from config.service_layer import SL_BASE, get_sl_session
from services.stock_transfer_service import post_stock_transfer_document, parse_excel_file

stock_transfer_bp = Blueprint('stock_transfer_bp', __name__)

@stock_transfer_bp.route('/stock_transfer/bulk', methods=['POST'])
def bulk_stock_transfer():
    if 'file' not in request.files:
        return jsonify({'error': 'file not provided'}), 400
    file = request.files['file']
    try:
        docs = parse_excel_file(file)
    except Exception as e:
        return jsonify({'error': 'failed parsing excel', 'details': str(e)}), 400

    remarks = request.form.get('remarks')
    if remarks:
        for d in docs: d.Remarks = remarks

    try:
        sess = get_sl_session()
    except Exception as e:
        return jsonify({'error': 'service layer login failed', 'details': str(e)}), 500

    results = []
    for doc in docs:
        res = post_stock_transfer_document(sess, doc)
        results.append({'FromWarehouse': doc.FromWarehouse, 'result': res})

    try: sess.post(f"{SL_BASE}/Logout", verify=False)
    except Exception: pass

    return jsonify({'documents': results}), 200
