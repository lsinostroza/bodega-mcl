class EtiquetaUbicacionPasillo:
    def __init__(self, BarCode):
        self.BarCode = BarCode

    def to_dict(self):
        return {
            "BarCode": self.BarCode
        }


    