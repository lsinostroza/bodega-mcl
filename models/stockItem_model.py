class StockItem:
    def __init__(self, TipoProducto, ItemCode, Descripcion, BOD01,BOD04, TEM01, ANF01, CPO01, Alternativo1, Alternativo2, Reemplazo
                 , EAN, CategoriaProducto,FamiliaProducto ):
        self.TipoProducto = TipoProducto
        self.ItemCode = ItemCode
        self.Descripcion = Descripcion
        self.BOD01 = BOD01
        self.BOD04 = BOD04
        self.TEM01 = TEM01
        self.ANF01 = ANF01
        self.CPO01 = CPO01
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
            "BOD01": self.BOD01,
            "BOD04": self.BOD04,
            "TEM01": self.TEM01,
            "ANF01": self.ANF01,
            "CPO01": self.CPO01,
            "Alternativo1": self.Alternativo1,
            "Alternativo2": self.Alternativo2,
            "Reemplazo": self.Reemplazo,
            "EAN": self.EAN,
            "CategoriaProducto": self.CategoriaProducto,
            "FamiliaProducto": self.FamiliaProducto

        }
         
         