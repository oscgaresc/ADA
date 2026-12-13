'''
Micro-reto 3: saldo inicial, propiedad saldo de solo lectura y lista de movimientos

Queremos añadir tres piezas clave del enunciado:

    - __init__(self, titular, saldo_inicial=0): si saldo_inicial < 0, lanza ValueError.
    - Guarda el saldo interno (por ejemplo self._saldo) y expón una propiedad saldo de
    solo lectura (solo @property, sin .setter), de modo que c.saldo funcione pero
    c.saldo = 500 lance AttributeError.
    - Cada cuenta guarda su propia lista self.movimientos con tuplas (tipo, cantidad).
    Al crearla, registra el movimiento inicial ("apertura", saldo_inicial).

        Ojo clásico en Python: crea self.movimientos = [("apertura", saldo_inicial)]
        dentro de __init__, nunca como argumento por defecto mutable en la firma
        (def __init__(..., movimientos=[])), para que distintas cuentas no compartan
        la misma lista.

Tu reto: añade __init__ con saldo_inicial=0, la propiedad saldo (solo lectura) y
self.movimientos con la tupla de apertura.
'''

class Cuenta:
    _contador = 0
    def __init__(self, titular, saldo_inicial=0):
        # Validaciones al inicio del __init__
        if saldo_inicial<0:
            raise ValueError(f"\u001B[31mERROR: {saldo_inicial} es negativo.\u001B[0m")
        
        self._saldo = float(saldo_inicial) # para poder modificarlo sin setter debe ser privado _saldo
        self.titular = titular  # Llama automáticamente a @titular.setter
        self.movimientos = []   
        if saldo_inicial: #  tuplas (tipo, cantidad)
            self.movimientos.append(("apertura", saldo_inicial)) # al ser mutable => nunca como atributo
        # Al final para que realice las validaciones antes de crear una cuenta
        
        Cuenta._contador += 1
        self.codigo = f"ES-{Cuenta._contador:04d}"


    # Método de clase que consulta un dato de la clase (cls._contador)
    @classmethod
    def num_cuentas(cls):
        return cls._contador

    # ------------------------ properties ---------------------------
    @property #propiedad modificable con setter pero sin deleter
    def titular(self):
        return self._titular

    # La validación de __init__ pasa directamente al setter
    @titular.setter
    def titular(self,valor):
        # Validación y limpieza
        if not isinstance(valor, str) or not valor.strip(): # usar or, no and
            raise ValueError(f"\u001B[31mERROR: {valor} no es un atributo \
                              str o está vacío\u001B[0m")
        self._titular = valor.strip().title() #_titular para no crear un bucle infinito.

    @property #propiedad de solo lectura sin setter ni deleter
    def saldo(self):
        return self._saldo #_saldo para no crear un bucle infinito.




if __name__ == '__main__':
    c1 = Cuenta("Ana")
    c2 = Cuenta("Luis") 
    print(c1.codigo)
    print(c2.codigo)
    c1.titular = 'pepe'
    print (c1.titular)
    print( c1.saldo)
    # c1.saldo = 500 # AttributeError: property 'saldo' of 'Cuenta' object has no setter