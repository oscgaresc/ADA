'''
Micro-reto 11 (cierre de Temperatura): @functools.total_ordering, __eq__ y __hash__

¡Ya estamos en el último paso de Temperatura! Queremos poder comparar dos
instancias de Temperatura (t1 == t2, t1 < t2, t1 <= t2, t1 > t2, t1 >= t2) y
también poder meter temperaturas en set o usarlas como claves de dict:

    __eq__(self, otro): si not isinstance(otro, Temperatura), devuelve
    NotImplemented (no lances excepción aquí; en Python devolver NotImplemented
    permite que Python pruebe otro.__eq__(self) o concluya que no son iguales).
    Si sí lo es, compara sus temperaturas en Celsius (ojo con los flotantes:
    puedes usar math.isclose(self._celsius, otro._celsius, rel_tol=1e-9, abs_tol=1e-9)
     o self._celsius == otro._celsius según prefieras).

    __lt__(self, otro): si not isinstance(otro, Temperatura), devuelve NotImplemented.
    Si sí lo es, devuelve self._celsius < otro._celsius.

    @functools.total_ordering: decorando la clase con @functools.total_ordering
    (importando from functools import total_ordering), Python genera
    automáticamente __le__, __gt__ y __ge__ a partir de __eq__ y __lt__.

    __hash__(self): al definir __eq__ en una clase, Python pone __hash__ = None
    por defecto (hace el objeto unhashable). Si implementas def __hash__(self): 
    return hash(round(self._celsius, 9)) (coherente con isclose a 1e-9), podrás
    usar Temperatura en conjuntos (set) y diccionarios (dict).

Tu reto: añade from functools import total_ordering (y import math si usas isclose),
decora Temperatura con @total_ordering e implementa __eq__, __lt__ y __hash__.
'''
import math
from functools import total_ordering

@total_ordering # Python genera automáticamente __le__, __gt__ y __ge__ a partir de __eq__ y __lt__.
class Temperatura:
    CERO_ABSOLUTO = -273.15

    @staticmethod # sin self o cls
    def es_valida(celsius):
        respuesta = False
        if isinstance(celsius,(int,float)) and not isinstance(celsius,bool):
            if celsius >= Temperatura.CERO_ABSOLUTO:
                respuesta = True
        return respuesta
    
    # ------------------------ properties ---------------------------
    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, valor):
        if not Temperatura.es_valida(valor):
            raise ValueError(f"\u001B[31mERROR: {valor} está por debajo "\
                             "del cero absoluto\u001B[0m")

        self._celsius = float(valor)

    # ---------------------- properties Calculadas -------------------------
    # Se calculan aprovechando self._celsius
    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32

    @fahrenheit.setter
    def fahrenheit(self, f):
        c = (f - 32)*5/9
        self.celsius = c # no a self._celsius para que pase por el setter

    @property
    def kelvin(self):
        return self._celsius + 273.15

    @kelvin.setter
    def kelvin(self, k):
        c = k - 273.15
        self.celsius = c # no a self._celsius para que pase por el setter
    
    # ------------------------ Valores iniciales ---------------------------
    def __init__(self, celsius = 0,):
        self.celsius = celsius # aprovecha el setter desde inicio

    # ------------- constructores alternativos con @classmethod ------------
    @classmethod
    def desde_fahrenheit(cls, f):
        c = (f - 32)*5/9
        return cls(c)
    
    @classmethod
    def desde_kelvin(cls, k):
        c = k - 273.15
        return cls(c)


    # operaciones básicas de una clase a través de sus métodos mágicos clásicos
    def __repr__(self):
        return f"Temperatura({self._celsius:g})"

    def __format__(self, spec):
        if spec == "": # spec vacío
            return f"{self._celsius:.2f} °C"
    
        lista = ['C','F','K']
        if not spec[-1].upper() in lista:
            raise ValueError(f"\u001B[31mERROR: escala no soportada\u001B[0m")

        # obteniendo el decimal de spec
        parte_dec = spec[:-1] # buscando la parte decimal sin la letra
        if parte_dec == "":
            decimal = 2
        elif parte_dec.startswith(".") and parte_dec[1:].isdigit():
            decimal = int(parte_dec[1:])
        else:
            raise ValueError(f"\u001B[31mERROR: formato inválido\u001B[0m")

        if spec[-1].upper() == lista[0]:
            respuesta = f"{self._celsius:.{decimal}f} °C"
        elif spec[-1].upper() == lista[1]:
            respuesta = f"{self.fahrenheit:.{decimal}f} °F"
        else:
            respuesta = f"{self.kelvin:.{decimal}f} K"            


        return respuesta

    # --------------------------- decoradores ------------------------------
    
    def __eq__(self, otro):
        if not isinstance(otro, Temperatura):
            # permite que Python pruebe otro.__eq__(self) o concluya que no son iguales
            return NotImplemented
        # math.isclose() para que haya un margen de error en la imprecisión de los float
        # al comparar
        return math.isclose(self._celsius, otro._celsius, rel_tol=1e-9, abs_tol=1e-9)
        # return self.celsius == otro.celsius         

    def __lt__(self,otro):
        if not isinstance(otro, Temperatura):
            # permite que Python pruebe otro.__eq__(self) o concluya que no son iguales
            return NotImplemented
        # Para evitar las desigualdades entre __eq__ y __lt__
        if math.isclose(self._celsius, otro._celsius, rel_tol=1e-9, abs_tol=1e-9):
            return False
        return self.celsius < otro.celsius 

    def __hash__(self): # al declarar __eq__, python pone __hash__ = None
        return hash(round(self._celsius, 9)) # coherente con coherente con isclose a 1e-9
    # de esta manera se puede usar set y dict




    
if __name__ == '__main__':
    # t1 = Temperatura(25)
    # t2 = Temperatura(-300) # ValueError: ERROR: -300
    # print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    # print(t2.celsius) 
    # print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    # print(f'Temperatura (kelvin): {t1.kelvin:.2f}')
    # t1.fahrenheit = 68 # TypeError: 'float' object is not callable
    # print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    # print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    # print(f'Temperatura (kelvin): {t1.kelvin:.2f}')
    # t1.kelvin = 0
    # print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    # print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    # print(f'Temperatura (kelvin): {t1.kelvin:.2f}')

    # t2 = Temperatura.desde_fahrenheit(68)
    # print()
    # print(repr(t2))
    # t3 = Temperatura.desde_kelvin(300)
    # print(repr(t3))

    t = Temperatura(25)
    print(t, t.fahrenheit, t.kelvin)
    print(f'{t} | {t:F} | {t:.1K} | {t:.0C}')
    t.fahrenheit = 212
    print(t)
    print(Temperatura.desde_kelvin(0), Temperatura.desde_fahrenheit(98.6))
    lista = [Temperatura(30), Temperatura(-5), Temperatura.desde_fahrenheit(32)]
    print(sorted(lista), max(lista))
    print(Temperatura(100) == Temperatura.desde_fahrenheit(212),
    Temperatura(10) >= Temperatura(5))
    print(Temperatura.es_valida(-300))
    try:
        t.kelvin = -1
    except ValueError as e:
        print('ValueError:', e)




        
