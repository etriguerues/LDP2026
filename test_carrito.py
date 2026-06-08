import unittest
from carrito import Carrito
class TestCarrito(unittest.TestCase):
    def setUp(self):
        self.mi_carrito = Carrito()

    def test_agregar_y_calcular_total(self ):
        self.mi_carrito.agrear_producto("Mango", 1.0)
        self.mi_carrito.agrear_producto("Anona", 30.0)
        self.assertEqual(self.mi_carrito.calcular_total(), 31.0)
        print(self.mi_carrito)

    def test_modificar_carrito(self):
        self.mi_carrito.agrear_producto("Aguacate", 2.0)
        nombre_producto = {p["nombre"] for p in self.mi_carrito.productos}

        self.assertIn("Aguacate", nombre_producto)

    def test_total_carrito_vacio(self):
        self.assertEqual(self.mi_carrito.calcular_total(), 0.0)


if __name__ == "__main__":
    unittest.main()
