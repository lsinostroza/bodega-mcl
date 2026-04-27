#from json import JSONEncoder

class NumerosLPN:
    def __init__(self, OrdenVenta,CardCode,CardName,Cita,OrdenCompra,Bodega
            ,TipoProducto,ItemCode,SKU,Local,Tienda,CantidadFinal,NumLPN,Guia,Embalaje,EAN13 ):
            self.OrdenVenta = OrdenVenta
            self.CardCode = CardCode
            self.CardName = CardName
            self.Cita = Cita
            self.OrdenCompra = OrdenCompra
            self.Bodega = Bodega
            self.TipoProducto = TipoProducto
            self.ItemCode = ItemCode
            self.SKU = SKU
            self.Local = Local
            self.Tienda = Tienda
            self.CantidadFinal = CantidadFinal
            self.NumLPN = NumLPN
            self.Guia = Guia
            self.Embalaje = Embalaje
            self.EAN13 = EAN13

    def to_dict(self):
        return {
             
            "OrdenVenta" : self.OrdenVenta,
            "CardCode" : self.CardCode,
            "CardName" : self.CardName,
            "Cita" : self.Cita,
            "OrdenCompra" : self.OrdenCompra,
            "Bodega" : self.Bodega,
            "TipoProducto" : self.TipoProducto,
            "ItemCode" : self.ItemCode,
            "SKU" : self.SKU,
            "Local" : self.Local,
            "Tienda" : self.Tienda,
            "CantidadFinal" : self.CantidadFinal,
            "NumLPN" : self.NumLPN,
            "Guia" : self.Guia,
            "Embalaje" : self.Embalaje,
            "EAN13" : self.EAN13
            
        }


