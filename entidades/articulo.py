"""En este modulo definiremos los articulos"""

"""Implemento una funcion de calcular total en esta clase
ya que de aqui dependeria calcular el precio de los articulos
que el usuario se lleve"""

class Articulo:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def calcular_total(precio, cantidad):
        """Implementación de la funcion"""
        resultado = (precio * cantidad) 
        """Devolver el resultado"""
        return resultado