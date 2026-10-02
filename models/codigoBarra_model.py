class CodigoBarra:
    def __init__(self,ItemCode, Descripcion,CodigoBarra,EAN,DUN14,UMP,TipoProducto,SKUCliente,Cliente,CardCode):

        self.ItemCode = ItemCode
        self.Descripcion = Descripcion
        self.CodigoBarra = CodigoBarra
        self.EAN = EAN
        self.DUN14 = DUN14
        self.UMP = UMP
        self.TipoProducto = TipoProducto
        self.SKUCliente = SKUCliente
        self.Cliente = Cliente
        self.CardCode = CardCode

    def to_dict(self):
        return {
            "ItemCode" : self.ItemCode,
            "Descripcion" : self.Descripcion,
            "CodigoBarra" : self.CodigoBarra,
            "EAN" : self.EAN,
            "DUN14" : self.DUN14,
            "UMP" : self.UMP,
            "TipoProducto" : self.TipoProducto,
            "SKUCliente" : self.SKUCliente,
            "Cliente" : self.Cliente,
            "CardCode" : self.CardCode
        }
    