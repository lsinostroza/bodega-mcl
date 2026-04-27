class DetalleOrdenEntregada:
    def __init__(self, Id, DocEntry,OrdenVenta,TipoProducto,ItemSolicitado,DescripcionSolicitado,QtySolicitado
                 ,ItemPickeado,DescripcionPickeado,QtyPickeado,Local,Tienda,SKU,CantidadFinal,Embalaje,NumLPN,Despacho,EAN13): 
            
            self.Id = Id
            self.DocEntry = DocEntry
            self.OrdenVenta = OrdenVenta
            self.TipoProducto = TipoProducto
            self.ItemSolicitado = ItemSolicitado
            self.DescripcionSolicitado = DescripcionSolicitado
            self.QtySolicitado = QtySolicitado
            self.ItemPickeado = ItemPickeado
            self.DescripcionPickeado = DescripcionPickeado
            self.QtyPickeado = QtyPickeado
            self.Local = Local
            self.Tienda = Tienda
            self.SKU = SKU
            self.CantidadFinal = CantidadFinal
            self.Embalaje = Embalaje
            self.NumLPN = NumLPN
            self.Despacho = Despacho
            self.EAN13 = EAN13

    def to_dict(self):
        return {
            "Id" : self.Id,
            "DocEntry" : self.DocEntry,
            "OrdenVenta" : self.OrdenVenta,
            "TipoProducto" : self.TipoProducto,
            "ItemSolicitado" : self.ItemSolicitado,
            "DescripcionSolicitado" : self.DescripcionSolicitado,
            "QtySolicitado" : self.QtySolicitado,
            "ItemPickeado" : self.ItemPickeado,
            "DescripcionPickeado" : self.DescripcionPickeado,
            "QtyPickeado" : self.QtyPickeado,
            "Local" : self.Local,
            "Tienda" : self.Tienda,
            "SKU" : self.SKU,
            "CantidadFinal" : self.CantidadFinal,
            "Embalaje" : self.Embalaje,
            "NumLPN" : self.NumLPN,
            "Despacho" : self.Despacho,
            "EAN13" : self.EAN13

        }
        