#finalizar Picking
class CerrarPicking:
    def __init__(self, OrdenVenta,CardCode,Direccion,Fecha,TipoEmbalaje,Cantidad,Peso ):

        self.OrdenVenta = OrdenVenta
        self.CardCode = CardCode
        self.Direccion = Direccion
        self.Fecha = Fecha
        self.TipoEmbalaje = TipoEmbalaje
        self.Cantidad = Cantidad
        self.Peso = Peso

    def to_dict(self):
        return {
            "OrdenVenta" : self.OrdenVenta,
            "CardCode" : self.CardCode,
            "Direccion" : self.Direccion,
            "Fecha" : self.Fecha,
            "TipoEmbalaje" : self.TipoEmbalaje,
            "Cantidad" : self.Cantidad,
            "Peso" : self.Peso
            
        }


