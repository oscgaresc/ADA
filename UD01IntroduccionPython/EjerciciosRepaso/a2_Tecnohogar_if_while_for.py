"""
Imagina que en TecnoHogar queremos aplicar una política de descuentos dinámica para
las compras según el número de unidades:

    - Pide al usuario mediante un bucle while que introduzca una cantidad de unidades
    mayor que 0. Si introduce 0 o un número negativo, el programa debe mostrar una
    advertencia y volver a pedirlo (controlando con try-except que introduzca un
    número entero válido).

    - Una vez que la cantidad sea válida, utiliza estructuras condicionales (if,
    elif, else) para aplicar un descuento sobre el subtotal base (por ejemplo, 100€
    por unidad):

        Si compra menos de 5 unidades: 0% de descuento.
        Si compra entre 5 y 10 unidades (inclusive): 5% de descuento.
        Si compra más de 10 unidades: 10% de descuento.

    - Utiliza un bucle for con range() para simular el registro de cada unidad
    comprada (imprimiendo por ejemplo: "Procesando unidad 1...", "Procesando unidad
    2...", etc.).

    - Muestra el precio final con el descuento aplicado.
"""
import math


try:
    
    producto = input("Introduzca artículo: ").strip()
    precio = float(input("Introduzca precio: ").strip())
    cantidad = 0
    while (cantidad <= 0):
        cantidad = int(input("Introduzca la cantidad: ").strip())
        if (cantidad <= 0):
            print(f"\u001B[33mWarning: Cantidad introducida incorrecta,"+
                  " vuelta a intentarlo\u001B[0m")
    descuento = ""
    if (cantidad < 5):
        subtotal = cantidad * precio
        descuento = "sin descuento"
    elif (cantidad <= 10):
         subtotal = cantidad * precio * 0.95
         descuento = "con 5% de descuento"
    else:
        subtotal = cantidad * precio * 0.90
        descuento = "con 10% de descuento"

    #subtotalRedondeado = math.ceil(subtotal)
    print()
    for i in range(1,cantidad+1):
        print(f"Procesando unidad {i} ...")

    print()
    print("---------------------------------")
    print("\tFACTURA SIMPLE")
    print("---------------------------------")
    print(f"producto: %s\nprecio total " \
        f"(%.2f x %d %s): %.2f €\n" % (producto,precio,cantidad,descuento,subtotal))

except ValueError:
    print(f"\u001B[31mERROR: No has añadido un número\u001B[0m")
finally:
    print(f"\u001B[33mFinaliza el programa, ¡hasta pronto!\u001B[0m")




