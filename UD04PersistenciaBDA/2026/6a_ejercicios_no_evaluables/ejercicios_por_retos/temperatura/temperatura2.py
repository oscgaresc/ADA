'''
Micro-reto 8: propiedades calculadas fahrenheit y kelvin (con setter)

Ahora entramos en una de las partes más interesantes de @property:
las propiedades calculadas que además tienen setter.

La idea es que la única fuente de verdad interna siga siendo self._celsius,
y que fahrenheit y kelvin se calculen al leerlas y conviertan a Celsius
asignando a self.celsius al escribirlas (así se valida automáticamente contra
el cero absoluto):

    * fahrenheit (°F = °C * 9 / 5 + 32):

        - Getter: devuelve (self._celsius * 9 / 5) + 32.
        - Setter: recibe un valor f, calcula su equivalente en Celsius 
        c = (f - 32) * 5 / 9 y hace self.celsius = c (pasará por es_valida
        y lanzará ValueError si está por debajo de -273.15 °C).

    * kelvin (K = °C + 273.15):

        - Getter: devuelve self._celsius + 273.15 (o usando
        abs(Temperatura.CERO_ABSOLUTO) si quieres reutilizar la constante).
        - Setter: recibe un valor k, calcula c = k - 273.15 y hace 
        self.celsius = c.

Tu reto: añade las propiedades fahrenheit y kelvin (cada una con su @property
y su @<propiedad>.setter) a Temperatura y pruébalas tanto leyendo
(t1.fahrenheit, t1.kelvin) como asignando (t1.fahrenheit = 68, t1.kelvin = 300).
'''
class Temperatura:
    CERO_ABSOLUTO = -273.15

    @staticmethod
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
    def fahrenheit(self, valor):
        c = (valor - 32)*5/9
        self.celsius = c # no a self._celsius para que pase por el setter

    @property
    def kelvin(self):
        return self._celsius + 273.15

    @kelvin.setter
    def kelvin(self, valor):
        c = valor - 273.15
        self.celsius = c # no a self._celsius para que pase por el setter
    
    # ------------------------ Valores iniciales ---------------------------
    def __init__(self, celsius = 0,):
        self.celsius = celsius # aprovecha el setter desde inicio


    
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
    t1.kelvin = 0
    print(f'\nTemperatura (ºC): {t1.celsius:.2f}')
    print(f'Temperatura (fahrenheit): {t1.fahrenheit:.2f}')
    print(f'Temperatura (kelvin): {t1.kelvin:.2f}')




        
