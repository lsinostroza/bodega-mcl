class ObtenerEntregaOV:
    def __init__(self, DocEntry, DocNum, CANCELED, DocStatus, ObjType, BaseRef ):
            self.DocEntry = DocEntry
            self.DocNum = DocNum
            self.CANCELED =CANCELED
            self.DocStatus = DocStatus
            self.ObjType= ObjType
            self.BaseRef = BaseRef

    def to_dict(self):
        return {
            "DocEntry" : self.DocEntry,
            "DocNum" : self.DocNum,
            "CANCELED" : self.CANCELED,
            "DocStatus" : self.DocStatus,
            "ObjType" : self.ObjType,
            "BaseRef" : self.BaseRef

        }


