class RepartosDespachoModel:
    def __init__(self, Repartos):
        self.repartos = Repartos

    def to_dict(self):
        return {
            "Repartos": self.repartos
        }
