class LogisticaDimensionModel:
    def __init__(self, TipoProducto, TipoItem, ItemCode, ItemName, CategoriaProducto, MasterItem, TipoEmbalaje, MasterCarton, LargoMC, AnchoMC, AltoMC, MCxUnidad, LargoUNCM, AnchoUNCM, AltoUNCM, PesoCajaUNKg, TipoEmbalajeUN, PesoCajaMaster, PesoInnerPack, PesoManual, PesoCubreMaletin, CodigoBarra, UnidadxPallet, Foto, Voltaje, CodigoFabrica, Imagen=None, Tipo=None, FechaRegistro=None):
        self.TipoProducto = TipoProducto
        self.TipoItem = TipoItem
        self.ItemCode = ItemCode
        self.ItemName = ItemName
        self.CategoriaProducto = CategoriaProducto
        self.MasterItem = MasterItem
        self.TipoEmbalaje = TipoEmbalaje
        self.MasterCarton = MasterCarton
        self.LargoMC = LargoMC
        self.AnchoMC = AnchoMC
        self.AltoMC = AltoMC
        self.MCxUnidad = MCxUnidad
        self.LargoUNCM = LargoUNCM
        self.AnchoUNCM = AnchoUNCM
        self.AltoUNCM = AltoUNCM
        self.PesoCajaUNKg = PesoCajaUNKg
        self.TipoEmbalajeUN = TipoEmbalajeUN
        self.PesoCajaMaster = PesoCajaMaster
        self.PesoInnerPack = PesoInnerPack
        self.PesoManual = PesoManual
        self.PesoCubreMaletin = PesoCubreMaletin
        self.CodigoBarra = CodigoBarra
        self.UnidadxPallet = UnidadxPallet
        self.Foto = Foto
        self.Voltaje = Voltaje
        self.CodigoFabrica = CodigoFabrica
        self.Imagen = Imagen
        self.Tipo = Tipo
        self.FechaRegistro = FechaRegistro

    def to_dict(self):
        return {
            'TipoProducto': self.TipoProducto,
            'TipoItem': self.TipoItem,
            'ItemCode': self.ItemCode,
            'ItemName': self.ItemName,
            'CategoriaProducto': self.CategoriaProducto,
            'MasterItem': self.MasterItem,
            'TipoEmbalaje': self.TipoEmbalaje,
            'MasterCarton': self.MasterCarton,
            'LargoMC': self.LargoMC,
            'AnchoMC': self.AnchoMC,
            'AltoMC': self.AltoMC,
            'MCxUnidad': self.MCxUnidad,
            'LargoUNCM': self.LargoUNCM,
            'AnchoUNCM': self.AnchoUNCM,
            'AltoUNCM': self.AltoUNCM,
            'PesoCajaUNKg': self.PesoCajaUNKg,
            'TipoEmbalajeUN': self.TipoEmbalajeUN,
            'PesoCajaMaster': self.PesoCajaMaster,
            'PesoInnerPack': self.PesoInnerPack,
            'PesoManual': self.PesoManual,
            'PesoCubreMaletin': self.PesoCubreMaletin,
            'CodigoBarra': self.CodigoBarra,
            'UnidadxPallet': self.UnidadxPallet,
            'Foto': self.Foto,
            'Voltaje': self.Voltaje,
            'CodigoFabrica': self.CodigoFabrica,
            'Imagen': self.Imagen,
            'Tipo': self.Tipo,
            'FechaRegistro': self.FechaRegistro

        }

    