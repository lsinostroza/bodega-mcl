class Items:
    def __init__(self, TipoProducto, ItemCode, ItemName, U_CategoriaProducto, Unidad, U_TipoItem, MasterItem, 
                 U_Fabrica, U_Tecnologia, Costo, Bodega, CodigoBarra, UbicacionSAP,
                 Ubicacion, Disponible, Stock, Comprometido, Arrivos   ):
            self.TipoProducto = TipoProducto
            self.ItemCode = ItemCode
            self.ItemName = ItemName
            self.U_CategoriaProducto = U_CategoriaProducto
            self.Unidad = Unidad
            self.U_TipoItem = U_TipoItem
            self.MasterItem = MasterItem
            self.U_Fabrica = U_Fabrica
            self.U_Tecnologia = U_Tecnologia
            self.Costo = Costo
            self.Bodega = Bodega
            self.CodigoBarra = CodigoBarra
            self.UbicacionSAP = UbicacionSAP
            self.Ubicacion = Ubicacion
            self.Disponible = Disponible
            self.Stock = Stock
            self.Comprometido = Comprometido
            self.Arrivos = Arrivos

    def to_dict(self):
        return {
            "TipoProducto" : self.TipoProducto,
            "ItemCode" : self.ItemCode,
            "ItemName" : self.ItemName,
            "CategoriaProducto" : self.U_CategoriaProducto,
            "Unidad" : self.Unidad,
            "TipoItem" : self.U_TipoItem,
            "MasterItem" : self.MasterItem,
            "Fabrica" : self.U_Fabrica,
            "Tecnologia" : self.U_Tecnologia,
            "Costo" : self.Costo,
            "Bodega" : self.Bodega,
            "CodigoBarra" : self.CodigoBarra,
            "UbicacionSAP" : self.UbicacionSAP,
            "Ubicacion" : self.Ubicacion,
            "Disponible" : self.Disponible,
            "Stock" : self.Stock,
            "Comprometido" : self.Comprometido,
            "Arrivos" : self.Arrivos

        }


