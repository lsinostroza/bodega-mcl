class PatenteDespachoModel:
    def __init__(self, Id, Patente):
        self.id = Id
        self.patente = Patente

    def to_dict(self):
        return {
            "Id": self.id,
            "Patente": self.patente
        }
        
