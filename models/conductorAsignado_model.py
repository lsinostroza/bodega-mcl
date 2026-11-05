class ConductorAsignado:
    def __init__(self, id,RUNConductor,	Nombre,	Patente=None, Destino=None, ZonaReparto=None, Activo=None):
        self.id = id
        self.RUNConductor = RUNConductor
        self.nombre = Nombre
        self.patente = Patente
        self.destino = Destino
        self.zonareparto = ZonaReparto
        self.activo = Activo

    def to_dict(self):
        return {
            'Id': self.id,
            'RUNConductor': self.RUNConductor,
            'Nombre': self.nombre,
            'Patente': self.patente,
            'Destino': self.destino,
            'ZonaReparto': self.zonareparto,
            'Activo': self.activo
        }