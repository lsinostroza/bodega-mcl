class StockTipoProducto:
    def __init__(self, TipoProducto,ItemCode,ItemName,Almacen,NombreAlmacen,Stock,Alternativo1,Alternativo2,Reemplazo,EAN,CategoriaProducto,FamiliaProducto,EstadoItem ):
            self.TipoProducto = TipoProducto
            self.ItemCode = ItemCode
            self.ItemName = ItemName
            self.Almacen = Almacen
            self.NombreAlmacen = NombreAlmacen
            self.Stock = Stock
            self.Alternativo1 = Alternativo1
            self.Alternativo2 = Alternativo2
            self.Reemplazo = Reemplazo
            self.EAN = EAN
            self.CategoriaProducto = CategoriaProducto
            self.FamiliaProducto = FamiliaProducto
            self.EstadoItem = EstadoItem

    def to_dict(self):
        return {
            "TipoProducto": self.TipoProducto,
            "ItemCode": self.ItemCode,
            "ItemName": self.ItemName,
            "Almacen": self.Almacen,
            "NombreAlmacen": self.NombreAlmacen,
            "Stock": self.Stock,
            "Alternativo1": self.Alternativo1,
            "Alternativo2": self.Alternativo2,
            "Reemplazo": self.Reemplazo,
            "EAN": self.EAN,
            "CategoriaProducto": self.CategoriaProducto,
            "FamiliaProducto": self.FamiliaProducto,
            "EstadoItem": self.EstadoItem
        }

    