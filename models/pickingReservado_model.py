class PickingReservado:
    def __init__(self, DocEntry,OrdenVenta,OrdenCompra,DocDate,CardCode,Cliente,Direccion,Destino,Grupo
            ,ItemSolicitado,Quantity,OrderEntry,PickStatus,EstatusPicking,Picking,FechaPicking,TipoProducto,Responsable
            ,ItemLiberado,Descripcion,Ubicacion,Reserva,Pickeado,Cantidad, Pickeo):

                self.DocEntry = DocEntry
                self.OrdenVenta = OrdenVenta
                self.OrdenCompra = OrdenCompra
                self.DocDate = DocDate
                self.CardCode = CardCode
                self.Cliente = Cliente
                self.Direccion = Direccion
                self.Destino = Destino
                self.Grupo = Grupo
                self.ItemSolicitado = ItemSolicitado
                self.Quantity = Quantity
                self.OrderEntry = OrderEntry
                self.PickStatus = PickStatus
                self.EstatusPicking = EstatusPicking
                self.Picking = Picking
                self.FechaPicking = FechaPicking
                self.TipoProducto = TipoProducto
                self.Responsable = Responsable
                self.ItemLiberado = ItemLiberado
                self.Descripcion = Descripcion
                self.Ubicacion = Ubicacion
                self.Reserva = Reserva
                self.Pickeado = Pickeado
                self.Cantidad = Cantidad
                self.Pickeo = Pickeo

    def to_dict(self):
        return {
            "DocEntry": self.DocEntry,
            "OrdenVenta": self.OrdenVenta,
            "OrdenCompra": self.OrdenCompra,
            "Quantity": self.Quantity,
            "DocDate": self.DocDate,
            "CardCode": self.CardCode,
            "Cliente": self.Cliente,
            "Direccion": self.Direccion,
            "Destino": self.Destino,
            "Grupo": self.Grupo,
            "ItemSolicitado": self.ItemSolicitado,
            "OrderEntry": self.OrderEntry,
            "PickStatus": self.PickStatus,
            "EstatusPicking": self.EstatusPicking,
            "Picking": self.Picking,
            "FechaPicking": self.FechaPicking,
            "TipoProducto": self.TipoProducto,
            "Responsable": self.Responsable,
            "ItemLiberado": self.ItemLiberado,
            "Descripcion": self.Descripcion,
            "Ubicacion": self.Ubicacion,
            "Reserva": self.Reserva,
            "Pickeado": self.Pickeado,
            "Cantidad": self.Cantidad,
            "Pickeo": self.Pickeo
        }