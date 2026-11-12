class RepartosDespachoModel:
    def __init__(self, Id, ZonaReparto):
        self.id = Id
        self.zona_reparto = ZonaReparto

    def to_dict(self):
        return {
            "Id": self.id,
            "ZonaReparto": self.zona_reparto
        }
