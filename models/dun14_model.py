class Dun14:
    def __init__(self, Entidad, Cliente, ItemCode, ItemName, SKU, EAN, DUN14, UMP, TipoProducto, TipoItem ):
            self.Entidad = Entidad
            self.Cliente = Cliente
            self.ItemCode = ItemCode
            self.ItemName = ItemName
            self.SKU = SKU
            self.EAN = EAN
            self.DUN14 = DUN14
            self.UMP = UMP
            self.TipoProducto = TipoProducto
            self.TipoItem = TipoItem

    def to_dict(self):
        return {
            "Entidad" : self.Entidad,
            "Cliente" : self.Cliente,
            "ItemCode" : self.ItemCode,
            "ItemName" : self.ItemName,
            "SKU" : self.SKU,
            "EAN" : self.EAN,
            "DUN14" : self.DUN14,
            "UMP" : self.UMP,
            "TipoProducto" : self.TipoProducto,
            "TipoItem" : self.TipoItem

        }


