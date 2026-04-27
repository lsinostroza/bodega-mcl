class ItemEntregado:
    def __init__(self, NumEntrega, OrdenVenta, TipoProducto, ItemSolicitado, QtySolicitado, ItemPickeado, QtyPickeado): 
        
            self.NumEntrega = NumEntrega
            self.OrdenVenta = OrdenVenta
            self.TipoProducto = TipoProducto
            self.ItemSolicitado = ItemSolicitado
            self.QtySolicitado = QtySolicitado
            self.ItemPickeado = ItemPickeado
            self.QtyPickeado = QtyPickeado

    def to_dict(self):
        return {
            "NumEntrega" : self.NumEntrega,
            "OrdenVenta" : self.OrdenVenta,
            "TipoProducto" : self.TipoProducto,
            "ItemSolicitado" : self.ItemSolicitado,
            "QtySolicitado" : self.QtySolicitado,
            "ItemPickeado" : self.ItemPickeado,
            "QtyPickeado" : self.QtyPickeado

        }
        