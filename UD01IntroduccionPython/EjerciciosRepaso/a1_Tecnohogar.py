"""
Diseña un pequeño script en Python para TecnoHogar que realice lo siguiente:
    - Pida al usuario mediante input() el nombre de un artículo de electrónica,
    su precio unitario (permite decimales) y la cantidad de unidades que se van a comprar.

    - Calcule el subtotal multiplicando el precio por la cantidad.

    - Utilice el módulo math para calcular el techo (math.ceil) del subtotal
    (redondeando siempre hacia arriba al siguiente número entero).

    - Muestre por pantalla un resumen formateado que incluya el nombre, el subtotal exacto,
    el subtotal redondeado, y verifique mediante la función type() que el precio introducido
    es efectivamente un float.
"""
import math


try:
    producto = input("Introduzca artículo: ").strip()
    precio = float(input("Introduzca precio: ").strip())
    cantidad = int(input("Introduzca la cantidad: ").strip())

    subtotal = cantidad * precio
    subtotalRedondeado = math.ceil(cantidad * precio) 
    print()
    print("---------------------------------")
    print("\tFACTURA SIMPLE")
    print("---------------------------------")
    print(f"producto: {producto}\n" \
        f"precio total ({precio} x {cantidad}): {subtotal} €\n" \
        f"precio total redondeado: {subtotalRedondeado} €")
    print(f"tipo de dato de precio: {type(precio)}")

except ValueError:
    print(f"\u001B[31mERROR: No has añadido un número\u001B[0m")
finally:
    print(f"\u001B[33mFinaliza el programa, ¡hasta pronto!\u001B[0m")




