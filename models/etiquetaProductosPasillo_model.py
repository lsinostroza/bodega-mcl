class EtiquetaProductosPasillo:
    def __init__(self, ItemCode, ItemName, TipoProducto, BarCode):
        self.ItemCode = ItemCode
        self.ItemName = ItemName
        self.TipoProducto = TipoProducto
        self.BarCode = BarCode

    def to_dict(self):
        return {
            "ItemCode": self.ItemCode,
            "ItemName": self.ItemName,
            "TipoProducto": self.TipoProducto,
            "BarCode": self.BarCode
        }


    