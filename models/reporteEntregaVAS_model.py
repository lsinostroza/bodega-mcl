#from json import JSONEncoder

class ReporteEntregaVAS:
    def __init__(self, Creador, OrdenVenta, Fecha, CardCode, Nombre, OrdenCompra, TipoDocumento, TipoVenta, DocEntry
                 , NumEntrega, CANCELED, FechaEntrega, VAS, FolioPref, FolioNum, GeneraDTE ):

            self.Creador = Creador
            self.OrdenVenta = OrdenVenta
            self.Fecha = Fecha
            self.CardCode = CardCode
            self.Nombre = Nombre
            self.OrdenCompra = OrdenCompra
            self.TipoDocumento = TipoDocumento
            self.TipoVenta = TipoVenta
            self.DocEntry = DocEntry
            self.NumEntrega = NumEntrega
            self.CANCELED = CANCELED
            self.FechaEntrega = FechaEntrega
            self.VAS = VAS
            self.FolioPref = FolioPref
            self.FolioNum = FolioNum
            self.GeneraDTE = GeneraDTE

    def to_dict(self):
        return {

            "Creador" : self.Creador,
            "OrdenVenta" : self.OrdenVenta,
            "Fecha" : self.Fecha,
            "CardCode" : self.CardCode,
            "Nombre" : self.Nombre,
            "OrdenCompra" : self.OrdenCompra,
            "TipoDocumento" : self.TipoDocumento,
            "TipoVenta" : self.TipoVenta,
            "DocEntry" : self.DocEntry,
            "NumEntrega" : self.NumEntrega,
            "CANCELED" : self.CANCELED,
            "FechaEntrega" : self.FechaEntrega,
            "VAS" : self.VAS,
            "FolioPref" : self.FolioPref,
            "FolioNum" : self.FolioNum,
            "GeneraDTE" : self.GeneraDTE

        }


