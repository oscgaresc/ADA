'''
Micro-reto 4: métodos ingresar(cantidad) y retirar(cantidad)

Queremos que la cuenta actualice su saldo y deje rastro en self.movimientos:

    * ingresar(self, cantidad):

        - Si cantidad <= 0, lanza ValueError.
        - Suma cantidad a self._saldo y añade ("ingreso", cantidad) a self.movimientos.

    * retirar(self, cantidad):

        - Si cantidad <= 0, lanza ValueError.
        - Si cantidad > self._saldo (saldo insuficiente), lanza ValueError.
        - Resta cantidad de self._saldo y añade ("retirada", cantidad) a
        self.movimientos.

Tu reto: escribe ingresar y retirar dentro de la clase y pruébalos con un
ingreso, una retirada válida y un caso que lance ValueError.

Micro-reto 5: COMISION_TRANSFERENCIA y método transferir(destino, cantidad)

En la clase definimos la constante de clase COMISION_TRANSFERENCIA = 0.50 y el método transferir(self, destino, cantidad):

    - Si destino no es una instancia de Cuenta (not isinstance(destino, Cuenta)), 
    lanza TypeError.
    - Si cantidad <= 0, lanza ValueError.
    - Calcula el total a descontar de la cuenta origen: total = cantidad + 
    Cuenta.COMISION_TRANSFERENCIA.
    - Si total > self._saldo (saldo insuficiente para cubrir cantidad + comisión), 
    lanza ValueError.
    - Descuenta total de self._saldo, anota el movimiento en self (por ejemplo 
    ("transferencia_enviada", cantidad) o ("retirada", ...) según tu criterio, siempre
    que quede claro) e ingresa cantidad en destino (destino.ingresar(cantidad)).

Tu reto: añade COMISION_TRANSFERENCIA = 0.50 y el método transferir(self, destino, cantidad)
a tu clase y pruébalo entre dos cuentas (y con un destino inválido).
'''

class Cuenta:
    _contador = 0
    COMISION_TRANSFERENCIA = 0.50 # constante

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
            raise ValueError(f"\u001B[31mERROR: {valor} no es un atributo  "\
                             f"str o está vacío\u001B[0m")
        self._titular = valor.strip().title() #_titular para no crear un bucle infinito.

    @property #propiedad de solo lectura sin setter ni deleter
    def saldo(self):
        return self._saldo #_saldo para no crear un bucle infinito.

    # ------------------------ métodos de instancia ---------------------------
    def ingresar(self, cantidad):
        if cantidad<=0:
            raise ValueError(f"\u001B[31mERROR: Solo se permite ingresar  "\
                             f"una cantidad positiva.\u001B[0m")
        self._saldo += cantidad
        self.movimientos.append(("ingreso", cantidad))

    def retirar(self, cantidad):
        if cantidad <= 0:
            raise ValueError(f"\u001B[31mERROR: Solo se permite retirar una "\
                             f"cantidad positiva.\u001B[0m")
        if cantidad > self._saldo:
            raise ValueError(f"\u001B[31mERROR: No es posible retirar {cantidad} "\
                             f"€, no tienes saldo suficiente\u001B[0m")
        self._saldo -= cantidad
        self.movimientos.append(("retirada", cantidad))

    def transferir(self, destino, cantidad):
        if not isinstance(destino, Cuenta):
            raise TypeError(f"\u001B[31mERROR: {destino} no existe la cuenta\u001B[0m")
        
        if destino is self: # Antes de comprobar realizar total
            raise ValueError(
                "\u001B[31mERROR: No se puede transferir a la misma cuenta.\u001B[0m"
            )
        if cantidad <= 0:
            raise ValueError(f"\u001B[31mERROR: Solo se permite retirar una "\
                            f"cantidad positiva.\u001B[0m")
        
        total = cantidad + Cuenta.COMISION_TRANSFERENCIA
        if total > self._saldo:
             raise ValueError(f"\u001B[31mERROR: No es posible retirar {total} "\
                                         f"€, no tienes saldo suficiente\u001B[0m")

        self._saldo -= total
        self.movimientos.append(("transferida", cantidad))
        self.movimientos.append(("comision", Cuenta.COMISION_TRANSFERENCIA))
        destino.ingresar(cantidad)


if __name__ == '__main__':
    c1 = Cuenta("Ana")
    c2 = Cuenta("Luis") 
    print(c1.codigo)
    print(c2.codigo)
    c1.titular = 'pepe'
    print (c1.titular)
    print( c1.saldo)
    # c1.saldo = 500 # AttributeError: property 'saldo' of 'Cuenta' object has no setter
    c1.ingresar(500)
    print(f"saldo de la cuenta de {c1.titular}: {c1.saldo} €")
    # c1.ingresar(-10) # ValueError: ERROR: ingreso negativa
    # c2.retirar(5) # ValueError: ERROR: saldo insuficiente
    # c2.retirar(0) # ValueError: ERROR: retirada 0
    print(f"saldo de la cuenta de {c2.titular}: {c2.saldo} €")
    c1.transferir(c2, 200)
    print(f"saldo de la cuenta de {c1.titular}: {c1.saldo} €")
    print(f"saldo de la cuenta de {c2.titular}: {c2.saldo} €")
