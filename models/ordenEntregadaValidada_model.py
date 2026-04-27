class OrdenEntregadaValidada:
    def __init__(self, DocEntry, OrdenVenta, CardCode, CardFName, CardName, NumAtCard, FechaOrden): 
        
            self.DocEntry = DocEntry
            self.OrdenVenta = OrdenVenta
            self.CardCode = CardCode
            self.CardFName = CardFName
            self.CardName = CardName
            self.NumAtCard = NumAtCard
            self.FechaOrden = FechaOrden

    def to_dict(self):
        return {
            "DocEntry" : self.DocEntry,
            "OrdenVenta" : self.OrdenVenta,
            "CardCode" : self.CardCode,
            "CardFName" : self.CardFName,
            "CardName" : self.CardName,
            "NumAtCard" : self.NumAtCard,
            "FechaOrden" : self.FechaOrden

        }
        