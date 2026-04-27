class Ordenes:
    def __init__(self, DocEntry,DocNum,Fecha,CardCode,CardName,FolioExterno,TipoVenta):
            self.DocEntry = DocEntry
            self.DocNum = DocNum
            self.Fecha = Fecha
            self.CardCode = CardCode
            self.CardName = CardName
            self.FolioExterno = FolioExterno
            self.TipoVenta = TipoVenta

    def to_dict(self):
        return {
            "DocEntry": self.DocEntry,
            "DocNum": self.DocNum,
            "Fecha": self.Fecha,
            "CardCode": self.CardCode,
            "CardName": self.CardName,
            "FolioExterno": self.FolioExterno,
            "TipoVenta": self.TipoVenta
        }
        