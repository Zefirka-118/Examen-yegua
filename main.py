from datetime import datetime
from entidades.articulo import Articulo
from entidades.cliente import Cliente
from entidades.venta import Venta

print("------------------------------")
print("Bienvenid@ a la tiendita Yegua")
print("------------------------------")


def mostrar_info():
    print("----- Articulos disponibles -----")
    print("1. Pan integral - $40")
    print("2. Pan blanco - $35")
    print("3. Baguette - $90")
    print("4. Jabon foca - $30")


# Creo los articulos
pan_integral = Articulo("Pan integral", 40, 100)
pan_blanco = Articulo("Pan blanco", 35, 100)
baguette = Articulo("Baguette", 90, 100)
jabon_foca = Articulo("Jabon foca", 30, 100)

print("¿Desea comprar articulos? (si/no)")
respuesta = input().lower()

if respuesta == "si":

    nombre = input("Ingrese su nombre: ")

    if nombre.strip() == "":
        print("Nombre no valido.")
    else:
        cliente = Cliente(nombre)  
        mostrar_info()

        opcion = input("Seleccione un articulo (1-4): ")
        cantidad = int(input("Cantidad: "))

        if opcion == "1":
            articulo = pan_integral
        elif opcion == "2":
            articulo = pan_blanco
        elif opcion == "3":
            articulo = baguette
        elif opcion == "4":
            articulo = jabon_foca
        else:
            print("Opcion no valida.")
            articulo = None

        if articulo:
            # Crear venta correctamente
            venta = Venta(
                articulo,
                cliente,
                datetime.now(),
                cantidad,
                0  # total inicial
            )

            venta.calcular_total()
            venta.mostrar_ticket()

else:
    print("Gracias por su visita, vuelva pronto.")