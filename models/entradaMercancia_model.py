#from json import JSONEncoder

class EntradaMercancia:
    def __init__(self, DocEntry, DocNum, TipoDocumento, CANCELED, ObjType, DocDate, Ref2, ItemCode, Quantity, WhsCode, TipoProducto ):
            self.DocEntry = DocEntry
            self.DocNum = DocNum
            self.TipoDocumento = TipoDocumento
            self.CANCELED = CANCELED
            self.ObjType = ObjType
            self.DocDate = DocDate
            self.Ref2 = Ref2
            self.ItemCode = ItemCode
            self.Quantity = Quantity
            self.WhsCode = WhsCode
            self.TipoProducto = TipoProducto

    def to_dict(self):
        return {
            "DocEntry" : self.DocEntry,
            "DocNum" : self.DocNum,
            "TipoDocumento" : self.TipoDocumento,
            "CANCELED" : self.CANCELED,
            "ObjType" : self.ObjType,
            "DocDate" : self.DocDate,
            "Ref2" : self.Ref2,
            "ItemCode" : self.ItemCode,
            "Quantity" : self.Quantity,
            "WhsCode" : self.WhsCode,
            "TipoProducto" : self.TipoProducto

        }


