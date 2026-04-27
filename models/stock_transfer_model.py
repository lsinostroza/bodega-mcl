from dataclasses import dataclass, field
from typing import List, Optional, Any

@dataclass
class BinAllocation:
    BinAbsEntry: int
    Quantity: float
    BinActionType: int = 1

@dataclass
class StockTransferLine:
    ItemCode: str
    Quantity: float
    WarehouseCode: Optional[str] = None
    StockTransferLinesBinAllocations: List[BinAllocation] = field(default_factory=list)

@dataclass
class StockTransferDocument:
    FromWarehouse: Optional[str] = None
    StockTransferLines: List[StockTransferLine] = field(default_factory=list)
    Remarks: Optional[str] = None
    DocDate: Optional[str] = None

