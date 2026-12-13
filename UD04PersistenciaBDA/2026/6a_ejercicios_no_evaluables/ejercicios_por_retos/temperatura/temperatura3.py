'''
Micro-reto 9: constructores alternativos desde_fahrenheit(f) y desde_kelvin(k) + __repr__
Ahora sí: constructores alternativos con @classmethod (sección 04 del temario):
   - @classmethod def desde_fahrenheit(cls, f): calcula c = (f - 32) * 5 / 9 y
    devuelve cls(c) (que creará una nueva Temperatura pasando por __init__ y su
    validación).
   - @classmethod def desde_kelvin(cls, k): calcula c = k - 273.15 y devuelve
   cls(c).
   - __repr__(self): devuelve f"Temperatura({self._celsius:g})".
   
Tu reto: añade desde_fahrenheit, desde_kelvin y __repr__ a Temperatura y pruébalos
(Temperatura.desde_fahrenheit(68), Temperatura.desde_kelvin(300) y print(repr(t1))).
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
            raise ValueError(f"\u001B[31mERROR: {valor} no es una temperatura valida\u001B[0m")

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




        
