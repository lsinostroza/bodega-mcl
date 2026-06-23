class StockItem:
    def __init__(self, TipoProducto, ItemCode, Descripcion, ENEA, TEMUCO, COPIAPO, Alternativo1, Alternativo2, Reemplazo
                 , EAN, CategoriaProducto,FamiliaProducto ):
        self.TipoProducto = TipoProducto
        self.ItemCode = ItemCode
        self.Descripcion = Descripcion
        self.ENEA = ENEA
        self.TEMUCO = TEMUCO
        self.COPIAPO = COPIAPO
        self.Alternativo1 = Alternativo1
        self.Alternativo2 = Alternativo2
        self.Reemplazo = Reemplazo
        self.EAN = EAN
        self.CategoriaProducto = CategoriaProducto
        self.FamiliaProducto = FamiliaProducto

    def to_dict(self):
        return {
            "TipoProducto": self.TipoProducto,
            "ItemCode": self.ItemCode,
            "Descripcion": self.Descripcion,
            "ENEA": self.ENEA,
            "TEMUCO": self.TEMUCO,
            "COPIAPO": self.COPIAPO,
            "Alternativo1": self.Alternativo1,
            "Alternativo2": self.Alternativo2,
            "Reemplazo": self.Reemplazo,
            "EAN": self.EAN,
            "CategoriaProducto": self.CategoriaProducto,
            "FamiliaProducto": self.FamiliaProducto

        }
         
         