#from json import JSONEncoder

class Entrega:
    def __init__(self, DocEntry,NumEntrega,OrdenVenta,CardCode,CardName,NumAtCard
            ,TipoProducto,ItemCode,Descripcion,Quantity,Local,Tienda,SKU,CantidadFinal,Embalaje,NumLPN
            ,Despacho,EAN13 ):
            self.DocEntry = DocEntry
            self.NumEntrega = NumEntrega
            self.OrdenVenta = OrdenVenta
            self.CardCode = CardCode
            self.CardName = CardName
            self.NumAtCard = NumAtCard
            self.TipoProducto = TipoProducto
            self.ItemCode = ItemCode
            self.Descripcion = Descripcion
            self.Quantity = Quantity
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
            "DocEntry" : self.DocEntry,
            "NumEntrega" : self.NumEntrega,
            "OrdenVenta" : self.OrdenVenta,
            "CardCode" : self.CardCode,
            "CardName" : self.CardName,
            "NumAtCard" : self.NumAtCard,
            "TipoProducto" : self.TipoProducto,
            "ItemCode" : self.ItemCode,
            "Descripcion" : self.Descripcion,
            "Quantity" : self.Quantity,
            "Local" : self.Local,
            "Tienda" : self.Tienda,
            "SKU" : self.SKU,
            "CantidadFinal" : self.CantidadFinal,
            "Embalaje" : self.Embalaje,
            "NumLPN" : self.NumLPN,
            "Despacho" : self.Despacho,
            "EAN13" : self.EAN13

        }


