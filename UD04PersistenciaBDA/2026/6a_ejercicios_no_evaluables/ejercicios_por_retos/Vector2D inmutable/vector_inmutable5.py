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
Micro-reto 5: __eq__ y __hash__

Vamos con el punto 5 del enunciado:

    __eq__(self, otro) (a == b): si not isinstance(otro, Vector2D), devuelve
    NotImplemented. Si lo es, compara sus componentes x e y (puedes usar
    math.isclose en ambas o self._x == otro._x and self._y == otro._y).

    __hash__(self): al ser inmutable y tener __eq__, implementa __hash__
    devolviendo hash((round(self._x, 9), round(self._y, 9)))(o hash((self._x, self._y))
    si usas igualdad exacta). Recuerda: objetos iguales (a == b) deben
    producir el mismo hash.

Tu reto: implementa __eq__ y __hash__ en Vector2D y pruébalos con
Vector2D(3, 4) == Vector2D(3.0, 4.0), Vector2D(3, 4) == (3, 4) y metiendo
vectores en un set.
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
    def x(self):
        return self._x


    @property # solo lectura
    def y(self):
        return self._y

    # --------------------- métodos mágicos -----------------------
    # nuevo vector (a + b)
    def __add__(self, otro):
        if isinstance (otro, Vector2D):
            return Vector2D(self._x + otro._x, self._y + otro._y)
        return NotImplemented

    # nuevo vector (a - b)
    def __sub__(self, otro):
        if isinstance (otro, Vector2D):
            return Vector2D(self._x - otro._x, self._y - otro._y)
        return NotImplemented
    
    # vector opuesto -a
    def __neg__(self):
        return Vector2D(- self._x , - self._y)

    # nuevo vector (a * b)
    def __mul__(self, otro):
        if Vector2D.es_valido(otro):
             return Vector2D(self._x * otro, self._y * otro)
        if isinstance (otro, Vector2D):
            return self._x * otro._x + self._y * otro._y # producto escalar
        return NotImplemented

    # nuevo vector (a * 3) el 3 está a la derecha
    def __rmul__(self, otro): # vector x valor (por la dcha)
        return self.__mul__(otro) 

    # nuevo vector (a / 2) 
    def __truediv__(self, otro):
         if Vector2D.es_valido(otro):
              if otro == 0:
                   raise ZeroDivisionError(f"\u001B[31mERROR: No se puede dividir"\
                                     f" por 0\u001B[0m")
              return Vector2D(self._x / otro , self._y / otro)              
         return NotImplemented

    # ---------------------__abs__, __bool__ y __iter__----------------------
    def __abs__(self):
         return math.hypot(self._x, self._y)

    def __bool__(self):
        return abs(self) != 0

    def __iter__(self):
         return iter((self._x, self._y))

    # ---------------------__eq__ y __hash__----------------------
    def __eq__(self, otro):
        if not isinstance(otro, Vector2D):
            return NotImplemented
                
        return math.isclose(self._x, otro._x, rel_tol=1e-9, abs_tol=1e-9)\
        and math.isclose(self._y, otro._y, rel_tol=1e-9, abs_tol=1e-9)

    def __hash__(self):
         return hash(round(self._x, 9), round(self.y, 9))
    


if __name__ == '__main__':
    a, b = Vector2D(3, 4), Vector2D(1, -2)
    print(f'Vector a ({a.x}, {a.y})')
    print(f'Vector b ({b.x}, {b.y})')
    print(a + b, a - b, -a)
    print(a * 2, 2 * a, a / 2)
    print(a * b, abs(a))  # falta a.normalizado()
    print(bool(Vector2D()), bool(a), a == Vector2D(3, 4))
    print(Vector2D(3, 4) == Vector2D(3.0, 4.0))
    print(Vector2D(3, 4) == (3, 4))



