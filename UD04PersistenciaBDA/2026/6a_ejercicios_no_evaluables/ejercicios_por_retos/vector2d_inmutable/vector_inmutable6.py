'''
Crea la clase Vector2D que represente vectores del plano inmutables:
1. Usa __slots__ = ('_x', '_y') y expón x e y como propiedades de solo lectura.
2. a + b , a - b → nuevo vector. -a → vector opuesto.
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
Micro-reto 6 (último de Vector2D): __repr__, normalizado() y angulo_con(otro)¡

Ya estamos en el tramo final de Vector2D! Nos quedan los métodos de representación
y geometría del punto 7 (más un __repr__ legible para depurar):

	- __repr__(self): devuelve algo claro como f"Vector2D({self._x:g}, {self._y:g})"
	- normalizado(self): devuelve un nuevo Vector2D unitario (módulo 1) en la misma
    dirección. Si el vector es nulo (not bool(self) o abs(self) == 0.0), lanza
    ZeroDivisionError. Si no, divide cada componente entre el módulo (modulo = abs(self)
    → Vector2D(self._x / modulo, self._y / modulo)).
	- angulo_con(self, otro): devuelve el ángulo entre self y otro en grados
    (math.degrees(...)).
		- Valida que otro sea Vector2D (si no, lanza TypeError).
		- Comprueba que ninguno de los dos sea nulo (si alguno tiene módulo cero,
        lanza ValueError o ZeroDivisionError según tu criterio; avisar con
        ValueError o ZeroDivisionError evita dividir entre cero).
		- Usa el producto escalar y los módulos:
		
		cos0 = a*b/||a||*||b||

Ojo con la coma flotante: si el coseno sale 1.0000000000000002 o -1.0000000000000002,
math.acos(...) lanzaría ValueError: math domain error. Acótalo entre -1.0 y 1.0
(max(-1.0, min(1.0, cos_theta))) antes de llamar a math.acos(...) y math.degrees(...).
Tu reto: escribe __repr__, normalizado(self) y angulo_con(self, otro).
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

    # nuevo vector (a * 3) el 3 está a la derecha, pero se utiliza __mul__
    # que está implementado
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
        return hash((round(self._x, 9), round(self.y, 9))) # se empaqueta la tupla

    # ------------__repr__, normalizado() y angulo_con(otro)-------------
    def __repr__(self):
        return f"Vector2D({self._x:g},{self._y:g})"
    # --------------------------- normalización --------------------
    def normalizado(self):
        if not bool(self) or abs(self) == 0:
            raise ZeroDivisionError(f"\u001B[31mERROR: No se puede dividir"\
                                                   f" por 0\u001B[0m")
        modulo = abs(self)
        # se puede utilizar truediv(modulo)?
        return Vector2D(self._x / modulo , self._y / modulo)

    def angulo_con(self, otro):
        if not isinstance(otro, Vector2D):
            raise TypeError(f"\u001B[31mERROR:{otro} no es una instancia de "\
                            f"Vector2D\u001B[0m")
        if not bool(self) or abs(self) == 0 or not bool(otro) or abs(otro) == 0:
            raise ZeroDivisionError(f"\u001B[31mERROR: No se puede calcular el ángulo"\
                                    f" con un vector nulo\u001B[0m")
        producto_escalar = self*otro
        modulo_a = abs(self)
        modulo_b = abs(otro)
        cos_theta = producto_escalar/(modulo_a*modulo_b)
        cos_acotado = max(-1.0, min(1.0, cos_theta)) 
        return math.degrees(math.acos(cos_acotado))

if __name__ == '__main__':
    a, b = Vector2D(3, 4), Vector2D(1, -2)
    print(a + b, a - b, -a)
    print(a * 2, 2 * a, a / 2)
    print(a * b, abs(a), a.normalizado())
    print(bool(Vector2D()), bool(a), a == Vector2D(3, 4))
    print(round(Vector2D(1, 0).angulo_con(Vector2D(0, 5)), 2))
    print({a, Vector2D(3, 4), b})
    x, y = a
    print(x, y, tuple(b))
    print(sum([a, b, Vector2D(1, 1)], Vector2D()))
    for prueba in (lambda: a + 5, lambda: setattr(a, 'x', 10), lambda: setattr(a, 'z', 1)):
        try:
            prueba()
        except (TypeError, AttributeError) as e:
            print(f'{type(e).__name__}: {e}')



