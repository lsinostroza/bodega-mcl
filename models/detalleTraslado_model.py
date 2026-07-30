class DetalleTraslado:
    def __init__(self, DocEntry,Solicitud,FechaSolicitud,Cancelado,Origen,Destino,
                 ItemSolicitado,Cantidad,ItemPickeado, Pickeo,Picking,FechaPicking,Status,Pickeador, Ubicacion ):
            self.DocEntry = DocEntry
            self.Solicitud = Solicitud
            self.FechaSolicitud = FechaSolicitud
            self.Cancelado = Cancelado
            self.Origen = Origen
            self.Destino = Destino
            self.ItemSolicitado = ItemSolicitado
            self.Cantidad = Cantidad
            self.ItemPickeado = ItemPickeado
            self.Pickeo = Pickeo
            self.Picking = Picking
            self.FechaPicking = FechaPicking
            self.Status = Status
            self.Pickeador = Pickeador
            self.Ubicacion = Ubicacion

    def to_dict(self):
        return {
            "DocEntry" : self.DocEntry,
            "Solicitud" : self.Solicitud,
            "FechaSolicitud" : self.FechaSolicitud,
            "Cancelado" : self.Cancelado,
            "Origen" : self.Origen,
            "Destino" : self.Destino,
            "ItemSolicitado" : self.ItemSolicitado,
            "Cantidad" : self.Cantidad,
            "ItemPickeado" : self.ItemPickeado,
            "Pickeo" : self.Pickeo,
            "Picking" : self.Picking,
            "FechaPicking" : self.FechaPicking,
            "Status" : self.Status,
            "Pickeador" : self.Pickeador,
            "Ubicacion" : self.Ubicacion

        }


