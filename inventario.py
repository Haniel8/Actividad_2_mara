"""
Módulo: inventario.py

Descripción:
Sistema simplificado de gestión de inventario en memoria.
Permite registrar, actualizar, consultar y listar productos.

Autor: (Tu nombre)
Fecha: (Hoy)
"""

from typing import Dict, List


class Producto:
    """
    Representa un producto dentro del inventario.
    """

    def __init__(self, nombre: str, cantidad: int):
        """
        Inicializa un producto.

        :param nombre: Nombre del producto
        :param cantidad: Cantidad disponible
        """
        self.nombre = nombre
        self.cantidad = cantidad

    def __repr__(self):
        return f"Producto(nombre='{self.nombre}', cantidad={self.cantidad})"


class Inventario:
    """
    Clase principal que gestiona los productos.
    """

    def __init__(self):
        """Inicializa el inventario vacío."""
        self._productos: Dict[str, Producto] = {}

    def registrar_producto(self, nombre: str, cantidad: int) -> None:
        """
        Registra un nuevo producto.

        :param nombre: Nombre del producto
        :param cantidad: Cantidad inicial
        :raises ValueError: Si la cantidad es negativa o el producto ya existe
        """
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")

        if nombre in self._productos:
            raise ValueError("El producto ya existe")

        self._productos[nombre] = Producto(nombre, cantidad)

    def actualizar_cantidad(self, nombre: str, cantidad: int) -> None:
        """
        Actualiza la cantidad de un producto existente.

        :param nombre: Nombre del producto
        :param cantidad: Nueva cantidad
        :raises ValueError: Si el producto no existe o cantidad inválida
        """
        if nombre not in self._productos:
            raise ValueError("El producto no existe")

        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")

        self._productos[nombre].cantidad = cantidad

    def consultar_producto(self, nombre: str) -> Producto:
        """
        Consulta un producto por nombre.

        :param nombre: Nombre del producto
        :return: Producto o None si no existe
        """
        return self._productos.get(nombre)

    def listar_productos(self) -> List[Producto]:
        """
        Lista todos los productos ordenados por nombre.

        :return: Lista de productos
        """
        return sorted(self._productos.values(), key=lambda p: p.nombre)