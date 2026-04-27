import io
import pandas as pd
from datetime import date
from typing import Dict, List
from config.service_layer import get_sl_session, SL_BASE, Session
from models.stock_transfer_model import StockTransferDocument, StockTransferLine, BinAllocation

COLUMN_MAP = {
    'itemcode': 'ItemCode',
    'quantity': 'Quantity',
    'from_warehouse': 'FromWarehouse',
    'to_warehouse': 'ToWarehouse',
    'to_bin_absentry': 'BinAbsEntry',
    'to_bin_quantity': 'BinQty',
    'remarks': 'Remarks',
}

def normalise_colname(c: str) -> str:
    return c.strip().lower().replace(' ', '_') if isinstance(c, str) else ''

def parse_excel_file(file_stream) -> List[StockTransferDocument]:
    df = pd.read_excel(file_stream, engine='openpyxl')
    df.columns = [normalise_colname(c) for c in df.columns]

    global_from_wh = None
    if 'from_warehouse' in df.columns and df['from_warehouse'].notnull().any():
        vals = df['from_warehouse'].dropna().unique()
        if len(vals) == 1:
            global_from_wh = vals[0]

    docs_by_fromwh: Dict[str, StockTransferDocument] = {}

    for _, row in df.iterrows():
        item = row.get('itemcode')
        qty = row.get('quantity')
        if pd.isna(item) or pd.isna(qty) or qty == 0:
            continue
        from_wh = row.get('from_warehouse') if not pd.isna(row.get('from_warehouse')) else global_from_wh
        to_wh = row.get('to_warehouse') if not pd.isna(row.get('to_warehouse')) else None
        bin_abs = row.get('to_bin_absentry') if 'to_bin_absentry' in df.columns and not pd.isna(row.get('to_bin_absentry')) else None
        bin_qty = row.get('to_bin_quantity') if 'to_bin_quantity' in df.columns and not pd.isna(row.get('to_bin_quantity')) else None

        key = str(from_wh) if from_wh else '__noglobal'
        if key not in docs_by_fromwh:
            docs_by_fromwh[key] = StockTransferDocument(FromWarehouse=from_wh, DocDate=str(date.today()))

        st_doc = docs_by_fromwh[key]
        matched_line = next((l for l in st_doc.StockTransferLines if l.ItemCode == str(item) and ((to_wh is None and l.WarehouseCode is None) or (to_wh == l.WarehouseCode))), None)

        if not matched_line:
            matched_line = StockTransferLine(ItemCode=str(item), Quantity=0.0, WarehouseCode=to_wh)
            st_doc.StockTransferLines.append(matched_line)

        matched_line.Quantity += float(qty)

        if bin_abs is not None:
            matched_line.StockTransferLinesBinAllocations.append(
                BinAllocation(BinAbsEntry=int(bin_abs), Quantity=float(bin_qty if bin_qty else qty))
            )

    return list(docs_by_fromwh.values())

def post_stock_transfer_document(sess: Session, doc: StockTransferDocument):
    payload = {}
    if doc.FromWarehouse: payload['FromWarehouse'] = doc.FromWarehouse
    if doc.Remarks: payload['Remarks'] = doc.Remarks
    if doc.DocDate: payload['DocDate'] = doc.DocDate

    lines = []
    for line in doc.StockTransferLines:
        l = {'ItemCode': line.ItemCode, 'Quantity': line.Quantity}
        if line.WarehouseCode: l['WarehouseCode'] = line.WarehouseCode
        if line.StockTransferLinesBinAllocations:
            l['StockTransferLinesBinAllocations'] = [
                {'BinAbsEntry': b.BinAbsEntry, 'Quantity': b.Quantity, 'BinActionType': b.BinActionType}
                for b in line.StockTransferLinesBinAllocations
            ]
        lines.append(l)
    payload['StockTransferLines'] = lines

    url = f"{SL_BASE}/StockTransfers"
    resp = sess.post(url, json=payload, verify=False)
    try:
        resp.raise_for_status()
    except Exception:
        return {'ok': False, 'status_code': resp.status_code, 'text': resp.text, 'payload': payload}
    return {'ok': True, 'json': resp.json()}