#Vamos a definir un modulo para calcular este royo

from entidades.articulo import Articulo
from entidades.cliente import Cliente
from datetime import datetime
class Venta:
    def __init__(self, articulo: Articulo, cliente: Cliente, fecha: datetime, cantidad_articulos: int, total: float):
        self.articulo = articulo
        self.cliente = cliente
        self.fecha = fecha
        self.cantidad_articulos = cantidad_articulos
        self.total = total

    def calcular_total(self):
        self.total = self.articulo.precio * self.cantidad_articulos
        return self.total

    def mostrar_ticket(self):
        print("----- Ticket -----")
        print(f"Articulo: {self.articulo}")
        print(f"cliente: {self.cliente}")
        print(f"fecha: {self.fecha}")
        print(f"Cantidad de articulos: {self.cantidad_articulos}")
        print(f"Total de su compra: {self.total}")
        print("--------------------")