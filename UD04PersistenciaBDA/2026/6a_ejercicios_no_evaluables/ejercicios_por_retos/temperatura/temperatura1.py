'''
Micro-reto 7: @staticmethod es_valida(celsius) y propiedad celsius

Recuerda qué hace especial a un @staticmethod: no recibe ni self ni cls; es
una función auxiliar agrupada dentro del espacio de nombres de la clase porque
tiene sentido conceptual junto a ella, pero no depende del estado de una instancia
ni de la clase.

Lo que vamos a montar en este primer bloque:

    @staticmethod def es_valida(celsius): devuelve True si celsius es un valor
    numérico (isinstance(celsius, (int, float)) y not isinstance(celsius, bool),
    ya que en Python bool es subclase de int) y celsius >= -273.15; en caso contrario,
    False.

    Propiedad celsius (@property y @celsius.setter):

        - El getter devuelve self._celsius.
        - El setter comprueba if not Temperatura.es_valida(valor): raise ValueError(...)
        y, si pasa, guarda self._celsius = float(valor).

    __init__(self, celsius=0): asigna self.celsius = celsius para aprovechar el setter
    desde el inicio.

Tu reto: escribe este primer bloque de Temperatura y pruébalo con un valor válido
(por ejemplo 25) y otro por debajo de -273.15 (por ejemplo -300).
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
        if not Temperatura.es_validad(valor):
            raise ValueError(f"\u001B[31mERROR: {valor} no es una temperatura valida\u001B[0m")

        self._celsius = valor
    
    # ------------------------ Valores iniciales ---------------------------
    def __init__(self, celsius = 0):
        self.celsius = celsius # aprovecha el setter desde inicio

    
if __name__ == '__main__':
    t1 = Temperatura(25)
    # t2 = Temperatura(-300) # ValueError: ERROR: -300
    print(t1.celsius)
    # print(t2.celsius) 
        
