class OrdenesEntregadas:
    def __init__(self, OrdenVenta,FechaOrden,CardFName,CardCode,CardName,NumAtCard,TipoDocumento
                 ,DocEntry,NumEntrega,FechaEntrega,TipoProducto,VAS,GeneraDTE,FolioNum,FolioFactura): 
        
            self.OrdenVenta = OrdenVenta
            self.FechaOrden = FechaOrden
            self.CardFName = CardFName
            self.CardCode = CardCode
            self.CardName = CardName
            self.NumAtCard = NumAtCard
            self.TipoDocumento = TipoDocumento
            self.DocEntry = DocEntry
            self.NumEntrega = NumEntrega
            self.FechaEntrega = FechaEntrega
            self.TipoProducto = TipoProducto
            self.VAS = VAS
            self.GeneraDTE = GeneraDTE
            self.FolioNum = FolioNum
            self.FolioFactura = FolioFactura

    def to_dict(self):
        return {
            "OrdenVenta" : self.OrdenVenta,
            "FechaOrden" : self.FechaOrden,
            "CardFName" : self.CardFName,
            "CardCode" : self.CardCode,
            "CardName" : self.CardName,
            "NumAtCard" : self.NumAtCard,
            "TipoDocumento" : self.TipoDocumento,
            "DocEntry" : self.DocEntry,
            "NumEntrega" : self.NumEntrega,
            "FechaEntrega" : self.FechaEntrega,
            "TipoProducto" : self.TipoProducto,
            "VAS" : self.VAS,
            "GeneraDTE" : self.GeneraDTE,
            "FolioNum" : self.FolioNum,
            "FolioFactura" : self.FolioFactura

        }
        