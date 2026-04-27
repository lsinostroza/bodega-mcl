class DetallePicking:

    def __init__(self, OrderEntry,DocNum, AbsEntry,PickDate, Responsable, Status,
                 TipoProductoSol, ItemSolicitado, DescripSol, Quantity, TipoProductoPick
                 , ItemPickeado, DescripPick, PickQtty):
            
            self.OrderEntry = OrderEntry
            self.DocNum = DocNum
            self.AbsEntry = AbsEntry
            self.PickDate = PickDate
            self.Responsable = Responsable
            self.Status = Status
            self.TipoProductoSol = TipoProductoSol
            self.ItemSolicitado = ItemSolicitado
            self.DescripSol = DescripSol
            self.Quantity = Quantity
            self.TipoProductoPick = TipoProductoPick
            self.ItemPickeado = ItemPickeado
            self.DescripPick = DescripPick
            self.PickQtty = PickQtty

    def to_dict(self):
        return {
            "OrderEntry" : self.OrderEntry,
            "DocNum" : self.DocNum,
            "AbsEntry" : self.AbsEntry,
            "PickDate" : self.PickDate,
            "Responsable" : self.Responsable,
            "Status" : self.Status,
            "TipoProductoSol" : self.TipoProductoSol,
            "ItemSolicitado" : self.ItemSolicitado,
            "DescripSol" : self.DescripSol,
            "Quantity" : self.Quantity,
            "TipoProductoPick" : self.TipoProductoPick,
            "ItemPickeado" : self.ItemPickeado,
            "DescripPick" : self.DescripPick,
            "PickQtty" : self.PickQtty

        }
        