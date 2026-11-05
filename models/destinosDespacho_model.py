class DestinosDespachoModel:
    def __init__(self, Destinos):
        self.destinos = Destinos

    def to_dict(self):
        return {
            "Destinos": self.destinos
        }
