"""
Módulo: test_inventario.py

Descripción:
Pruebas automatizadas del sistema de inventario usando unittest.

Se validan:
- Registro de productos
- Actualización de cantidades
- Consulta de productos
- Listado de productos
- Manejo de errores

Autor: (Haniel de la rosa)
"""

import unittest
from inventario import Inventario, Producto


class TestInventario(unittest.TestCase):
    """
    Clase de pruebas para Inventario.
    """

    def setUp(self):
        """
        Se ejecuta antes de cada prueba.
        Crea un inventario limpio.
        """
        self.inv = Inventario()

    # -----------------------------
    # PRUEBAS DE REGISTRO
    # -----------------------------

    def test_registrar_producto_exitoso(self):
        """Debe registrar un producto correctamente."""
        self.inv.registrar_producto("Laptop", 10)

        producto = self.inv.consultar_producto("Laptop")

        self.assertIsNotNone(producto)
        self.assertEqual(producto.nombre, "Laptop")
        self.assertEqual(producto.cantidad, 10)

    def test_registrar_producto_cantidad_negativa(self):
        """No debe permitir registrar con cantidad negativa."""
        with self.assertRaises(ValueError):
            self.inv.registrar_producto("Mouse", -5)

    def test_registrar_producto_duplicado(self):
        """No debe permitir productos duplicados."""
        self.inv.registrar_producto("Teclado", 5)

        with self.assertRaises(ValueError):
            self.inv.registrar_producto("Teclado", 10)

    # -----------------------------
    # PRUEBAS DE ACTUALIZACIÓN
    # -----------------------------

    def test_actualizar_cantidad_exitoso(self):
        """Debe actualizar la cantidad correctamente."""
        self.inv.registrar_producto("Mouse", 5)

        self.inv.actualizar_cantidad("Mouse", 20)

        producto = self.inv.consultar_producto("Mouse")
        self.assertEqual(producto.cantidad, 20)

    def test_actualizar_producto_inexistente(self):
        """Debe fallar si el producto no existe."""
        with self.assertRaises(ValueError):
            self.inv.actualizar_cantidad("NoExiste", 10)

    def test_actualizar_cantidad_negativa(self):
        """No debe permitir cantidades negativas."""
        self.inv.registrar_producto("Monitor", 10)

        with self.assertRaises(ValueError):
            self.inv.actualizar_cantidad("Monitor", -3)

    # -----------------------------
    # PRUEBAS DE CONSULTA
    # -----------------------------

    def test_consultar_producto_existente(self):
        """Debe retornar un producto existente."""
        self.inv.registrar_producto("Teclado", 8)

        producto = self.inv.consultar_producto("Teclado")

        self.assertIsInstance(producto, Producto)
        self.assertEqual(producto.nombre, "Teclado")

    def test_consultar_producto_inexistente(self):
        """Debe retornar None si no existe."""
        producto = self.inv.consultar_producto("NoExiste")

        self.assertIsNone(producto)

    # -----------------------------
    # PRUEBAS DE LISTADO
    # -----------------------------

    def test_listar_productos(self):
        """Debe listar todos los productos."""
        self.inv.registrar_producto("B", 2)
        self.inv.registrar_producto("A", 1)

        lista = self.inv.listar_productos()

        self.assertEqual(len(lista), 2)

    def test_listar_productos_ordenados(self):
        """Debe retornar productos ordenados por nombre."""
        self.inv.registrar_producto("Z", 1)
        self.inv.registrar_producto("A", 1)

        lista = self.inv.listar_productos()

        self.assertEqual(lista[0].nombre, "A")
        self.assertEqual(lista[1].nombre, "Z")


if __name__ == "__main__":
    unittest.main()
    