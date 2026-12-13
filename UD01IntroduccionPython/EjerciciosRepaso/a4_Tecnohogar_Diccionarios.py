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


def calcula_total_compra(precio, cantidad):
    """
    Calcula el precio total a partir del precio del producto y la cantidad

    Args:
        precio(Double): precio de un producto
        cantidad(Int): cantidad de productos
        
    
    Returns:
        subtotal(Double): precio del total de productos        
    """
    if (cantidad < 5):
        subtotal = cantidad * precio
    elif (cantidad <= 10):
         subtotal = cantidad * precio * 0.95
    else:
        subtotal = cantidad * precio * 0.90
    return subtotal

def indica_descuento(cantidad):
    """
    Indica si se aplica o no descuento al precio de un producto

    Args:
        cantidad(Int): Cantidad que indica la condición de descuento

    Returns:
        out(String): si se aplica descuento o si no
    """ 
    return "(precio normal)" if (cantidad < 5) else "(Descuento aplicado)"

# creando diccionario con 3 productos
dicProductos = {"televisor":350.0,"auriculares":45.5, "ratón":20.0 }

try:
    print(f"Productos del Catálogo:")
    for k,v in dicProductos.items():                        
        print(f"- {k:<12}------->{v:>6}")
    
    producto = input("\nIndica el nombre del artículo seleccionado: ").lower().strip()
    precio = dicProductos[producto]
    cantidad = 0
    while (cantidad <= 0):
        cantidad = int(input("Introduzca la cantidad: ").strip())
        if (cantidad <= 0):
            print(f"\u001B[33mWarning: Cantidad introducida incorrecta,"+
                " vuelta a intentarlo\u001B[0m")

    subtotal = calcula_total_compra(precio, cantidad)
    descuento = indica_descuento(cantidad)

    print()
    for i in range(1,cantidad+1):
        print(f"Procesando unidad {i} ...")

    print()
    print("---------------------------------")
    print("\tFACTURA SIMPLE")
    print("---------------------------------")
    print(f"producto: {producto}\nprecio total ({precio:.2f} € x {cantidad}):"+
           f" {subtotal:.2f} € {descuento}\n")
    # print(f"producto: %s\nprecio total " \
    #     f"(%.2f x %d): %.2f € %s\n" % (producto,precio,cantidad,subtotal,descuento))
    
except ValueError:
    print(f"\u001B[31mERROR: No has añadido un número\u001B[0m")
except KeyError:
    print(f"\u001B[31m\nERROR: {producto.upper()} no aparece en el catálogo\u001B[0m\n")
finally:
    print(f"\u001B[33mFinaliza el programa, ¡hasta pronto!\u001B[0m")




