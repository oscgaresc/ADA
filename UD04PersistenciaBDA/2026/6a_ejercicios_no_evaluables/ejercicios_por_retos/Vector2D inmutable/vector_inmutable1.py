'''
Crea la clase Vector2D que represente vectores del plano inmutables:
1. Usa __slots__ = ('_x', '_y') y expón x e y como propiedades de solo lectura.
2. a + b , a - b → nuevo vector. -a → vector opuesto.
2DAM · ADA · UD4.1 POO en Python · Ejercicios 3 / 13
3. a * 3 y 3 * a → vector escalado; a * b (dos vectores) → producto escalar (un número). a / 2
→ vector.
4. abs(a) → módulo ( math.hypot ). bool(a) es False solo para el vector nulo.
5. a == b compara componentes. Al ser inmutable, puede ser hashable: implementa __hash__ para
usarlo en conjuntos.
6. __iter__ para poder desempaquetar: x, y = a y tuple(a) .
7. Métodos normalizado() (vector de módulo 1; el vector nulo lanza ZeroDivisionError ) y
angulo_con(otro) en grados.
8. Con operandos no soportados ( a + 5 ) devuelve NotImplemented para que Python lance el
TypeError adecuado.

------------------------------------------------------------------------------------------

Micro-reto 1: __slots__, __init__ y propiedades de solo lectura x e y

En una clase inmutable con __slots__ = ('_x', '_y'):

    - __slots__ impide que se cree __dict__ por instancia (ahorra memoria y evita
    añadir atributos accidentales por error, como v.z = 1).

    - En __init__(self, x=0.0, y=0.0), valida que x e y sean números válidos (recuerda
    excluir bool y rechazar nan/inf con math.isfinite si quieres blindarlo) y
    asígnalos a self._x y self._y convertidos a float.

    - Expón x e y como @property de solo lectura (sin setter, para que v.x = 5 lance
    AttributeError).

Tu reto: escribe el esqueleto inicial de Vector2D con __slots__, __init__ y las
propiedades x e y, y pruébalo creando un vector y comprobando que v.x = 10 falla
como debe.
'''

import math


class Vector2D:
    __slots__ = ('_x', '_y')

    @staticmethod # sin self o cls
    def es_valido(valor):
        return (isinstance(valor,(int,float)) 
               and not isinstance(valor,bool)
                and math.isfinite(valor)) # sin if

    def __init__(self, x=0.0, y=0.0):
        if not Vector2D.es_valido(x):
            raise ValueError(f"\u001B[31mERROR: x = {x} no es un vector"\
                                     f" válido\u001B[0m")
        if not Vector2D.es_valido(y):
                    raise ValueError(f"\u001B[31mERROR: y = {y} no es un vector"\
                                     f" válido\u001B[0m")
        self._x = float(x)
        self._y = float(y)

    # ------------------------ properties ---------------------------
    @property # solo lectura
    def vector_x(self):
        return self._x


    @property # solo lectura
    def vector_y(self):
        return self._y


if __name__ == '__main__':
    a, b = Vector2D(3, 4), Vector2D(1, -2)
    print(f'Vector a ({a.vector_x}, {a.vector_x})')
    print(f'Vector b ({b.vector_x}, {b.vector_x})')
    # print(a + b, a - b, -a)
    # print(a * 2, 2 * a, a / 2)



