class UbicacionItem:
    def __init__(self, TipoItem,ItemCode,Ubicacion,Stock,Almacen,Descripcion, TipoUbicacion,CodUbicacion, ItemRestringido, TransaccionRestringida):
        self.TipoItem = TipoItem
        self.ItemCode = ItemCode
        self.Ubicacion = Ubicacion
        self.Stock = Stock
        self.Almacen = Almacen
        self.Descripcion = Descripcion
        self.TipoUbicacion = TipoUbicacion
        self.codUbicacion = CodUbicacion
        self.ItemRestringido = ItemRestringido
        self.TransaccionRestringida = TransaccionRestringida

    def to_dict(self):
        return {
            "TipoItem": self.TipoItem,
            "ItemCode": self.ItemCode,
            "Ubicacion": self.Ubicacion,
            "Stock": self.Stock,
            "Almacen": self.Almacen,
            "Descripcion": self.Descripcion,
            "TipoUbicacion": self.TipoUbicacion,
            "CodUbicacion": self.codUbicacion,
            "ItemRestringido": self.ItemRestringido,
            "TransaccionRestringida": self.TransaccionRestringida
        }