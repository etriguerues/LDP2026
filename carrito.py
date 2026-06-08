import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
class Carrito:
    """
    Clase que simula un carrito de compras
    """
    def __init__(self):
        self.productos = []

    def agrear_producto(self, nombre, precio):
        """Agrega un producto al carrito"""
        self.productos.append({"nombre": nombre, "precio": precio})
        logging.info(f"Agregando producto: {nombre} precio: {precio}")

    def calcular_total(self):
        """ Calcula la suma total de los productos """
        total = 0
        for producto in self.productos:
            total += producto["precio"]
        logging.info(f"Total: {total}")
        return total
    def __str__(self):
        """ Devuelve el texto del carrito """
        if not self.productos:
            return "No hay productos"

        detalle = "Contenido:\n "
        for p in self.productos:
            detalle += f"-{p['nombre']} : ${p['precio']}\n"
        return detalle