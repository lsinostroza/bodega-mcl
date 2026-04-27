
# models/productosImagenes_model.py

class ImagenProducto:
    """
    Modelo para representar la imagen asociada a un producto.
    """
    def __init__(self, tipo_producto, item_code, item_name, categoria_producto, imagen, tipo_mime):
        self.TipoProducto = tipo_producto          # e.g., 'HERRAMIENTAS'
        self.ItemCode = item_code                  # código del item (clave)
        self.ItemName = item_name                  # nombre del producto
        self.CategoriaProducto = categoria_producto
        self.Imagen = imagen                       # bytes o string (latin1/base64) según lo que devuelva el servicio
        self.Tipo = tipo_mime                      # mime type: 'image/jpeg', 'image/png', etc.

    def to_dict(self):
        """
        Convierte a dict serializable. No fuerza base64 aquí: se respeta lo que entrega el servicio.
        Si quieres siempre base64, haz la conversión en el servicio.
        """
        return {
            "TipoProducto": self.TipoProducto,
            "ItemCode": self.ItemCode,
            "ItemName": self.ItemName,
            "CategoriaProducto": self.CategoriaProducto,
            "Imagen": self.Imagen,
            "Tipo": self.Tipo
        }
