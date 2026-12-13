'''
Micro-reto 10: __format__(self, spec) personalizado

Entramos en un método mágico súper chulo y muy de examen: 
__format__(self, format_spec) (sección 05 del índice). Cada vez que
escribes f"{t:F}", f"{t:.1K}" o f"{t}", Python llama a t.__format__(spec)
pasándole la cadena que va después de los dos puntos : (o "" si
no hay dos puntos).
   
   * Reglas del enunciado para spec:

        -Si spec == "" (cadena vacía, como en f"{t}"), usa escala "C" y
        2 decimales (o muestra el valor con 2 decimales en °C, por
        ejemplo f"{self._celsius:.2f} °C").
        - La última letra de spec indica la escala: "C", "F" o "K" (si no
        termina en C, F o K —ignorando mayúsculas/minúsculas con .upper()—,
        por defecto escala "C" y el spec completo puede indicar los
        decimales, p. ej. ".1" o "").
        - Lo anterior a esa última letra indica los decimales (por defecto
        2 decimales si no se especifica precisión, por ejemplo si spec es
        "F" → 2 decimales; si es ".1K" → 1 decimal).
        Si se indica una escala no soportada o un formato inválido, lanza
        ValueError.

Pista práctica: si spec es "", escala = "C" y decimales = 2. Si no está vacío,
mira spec[-1].upper(): si está en ("C", "F", "K"), esa es escala y la parte
anterior es parte_num = spec[:-1]; si parte_num empieza por "." y
parte_num[1:].isdigit(), decimales = int(parte_num[1:]);
si parte_num == "", decimales = 2.

Tu reto: implementa __format__(self, spec) en Temperatura y pruébalo con
f"{t1}", f"{t1:F}", f"{t1:.1K}" y f"{t1:.0C}".
'''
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

    # constructores alternativos con @classmethod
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
        parte_dec = spec[:-1].upper() # buscando la parte decimal sin la letra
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



    
if __name__ == '__main__':
    t1 = Temperatura(25)
    # t2 = Temperatura(-300) # ValueError: ERROR: -300
    print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    # print(t2.celsius) 
    print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    print(f'Temperatura (kelvin): {t1.kelvin:.2f}')
    t1.fahrenheit = 68 # TypeError: 'float' object is not callable
    print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    print(f'Temperatura (kelvin): {t1.kelvin:.2f}')
    # t1.kelvin = 0
    # print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    # print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    # print(f'Temperatura (kelvin): {t1.kelvin:.2f}')

    t2 = Temperatura.desde_fahrenheit(68)
    print()
    print(repr(t2))
    t3 = Temperatura.desde_kelvin(300)
    print(repr(t3))




        
