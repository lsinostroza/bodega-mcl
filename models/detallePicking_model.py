class DetallePicking:

    def __init__(self, DocNum,DocDate,CardCode,CardName,NumAtCard,TipoProducto,ItemSolicitado, ItemName,Solicitado,CodSucursal,Picking
                 ,Capturador,ItemPickeado,RelQtty,PickQtty):
            
            self.DocNum = DocNum
            self.DocDate = DocDate
            self.CardCode = CardCode
            self.CardName = CardName
            self.NumAtCard = NumAtCard
            self.TipoProducto = TipoProducto
            self.ItemSolicitado = ItemSolicitado
            self.ItemName = ItemName
            self.Solicitado = Solicitado
            self.CodSucursal = CodSucursal
            self.Picking = Picking
            self.Capturador = Capturador
            self.ItemPickeado = ItemPickeado
            self.RelQtty = RelQtty
            self.PickQtty = PickQtty


    def to_dict(self):
        return {
            "DocNum" : self.DocNum,
            "DocDate" : self.DocDate,
            "CardCode" : self.CardCode,
            "CardName" : self.CardName,
            "NumAtCard" : self.NumAtCard,
            "TipoProducto" : self.TipoProducto,
            "ItemSolicitado" : self.ItemSolicitado,
            "ItemName" : self.ItemName,
            "Solicitado" : self.Solicitado,
            "CodSucursal" : self.CodSucursal,
            "Picking" : self.Picking,
            "Capturador" : self.Capturador,
            "ItemPickeado" : self.ItemPickeado,
            "RelQtty" : self.RelQtty,
            "Pickeo" : self.PickQtty

        }
        