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

Micro-reto 3: __mul__, __rmul__ y __truediv__

Ahora toca la multiplicación y la división (punto 3 del enunciado):

    __mul__(self, otro) (a * 3 o a * b):

        - Si Vector2D.es_valido(otro): devuelve Vector2D(self._x * otro,
        self._y * otro).

        - Si isinstance(otro, Vector2D): devuelve el producto escalar
        (self._x * otro._x + self._y * otro._y).

        - Si no: devuelve NotImplemented.

    __rmul__(self, otro) (3 * a): devuelve self.__mul__(otro).

    __truediv__(self, otro) (a / 2):

        - Si Vector2D.es_valido(otro): si otro == 0, lanza ZeroDivisionError;
        si no, devuelve Vector2D(self._x / otro, self._y / otro).

        - Si no: devuelve NotImplemented.

¿Cómo escribirías __mul__, __rmul__ y __truediv__?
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

    # ---------------------__mul__, __rmul__ y __truediv__----------------------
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
        

    

if __name__ == '__main__':
    a, b = Vector2D(3, 4), Vector2D(1, -2)
    print(f'Vector a ({a.x}, {a.y})')
    print(f'Vector b ({b.x}, {b.y})')
    print(a + b, a - b, -a)
    print(a * 2, 2 * a, a / 2)



