'''
Micro-reto 6: __str__ y __repr__
Cerramos el bloque de CuentaBancaria con dos métodos mágicos clásicos (sección 05 del índice):  

      - __str__(self): representación legible para humanos, con formato 
      ES-0001 · Ana García · 119.50 € (fíjate en el separador · con espacios
      y en los dos decimales :.2f del saldo).
      - __repr__(self): representación técnica/inequívoca para depuración, con formato
      CuentaBancaria('Ana García', 119.5) (o con el nombre de tu clase si la llamas Cuenta,
      usando !r para las comillas simples del titular y :g para que 119.5 no fuerce ceros
      extra si no tocan).

Tu reto: escribe __str__ y __repr__ dentro de la clase y pruébalos con print(c1) y repr(c1).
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
            raise ValueError(f"\u001B[31mERROR: El titular debe ser una cadena "\
                             f"no vacía\u001B[0m")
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
                            f"€, saldo insuficiente ({self.saldo} €)\u001B[0m")
        self._saldo -= cantidad
        self.movimientos.append(("retirada", cantidad))

    def transferir(self, destino, cantidad):
        if not isinstance(destino, Cuenta):
            raise TypeError(f"\u001B[31mERROR: {destino} no existe la cuenta\u001B[0m")
        
        if destino is self: # Antes de comprobar realizar total
            raise ValueError(
                "\u001B[31mERROR: No se puede transferir a la misma"\
                    " cuenta.\u001B[0m"
            )
        if cantidad <= 0:
            raise ValueError(f"\u001B[31mERROR: Solo se permite retirar una "\
                            f"cantidad positiva.\u001B[0m")
        
        total = cantidad + Cuenta.COMISION_TRANSFERENCIA
        if total > self._saldo:
             raise ValueError(f"\u001B[31mERROR: No es posible retirar {cantidad} "\
                            f"€, saldo insuficiente ({self.saldo} €)\u001B[0m")

        self._saldo -= total
        self.movimientos.append(("transferida", cantidad))
        self.movimientos.append(("comision", Cuenta.COMISION_TRANSFERENCIA))
        destino.ingresar(cantidad)

    # operaciones básicas de una clase a través de sus métodos mágicos clásicos
    def __str__(self):
        return f'{self.codigo} . {self.titular} . {self._saldo} €'
    def __repr__(self):
        return f'CuentaBancaria({self.titular!r}, {self._saldo})'


if __name__ == '__main__':
    ana = Cuenta('ana garcía', 100)
    luis = Cuenta('Luis Pérez')
    ana.ingresar(50)
    ana.transferir(luis, 30)
    print(ana)
    print(luis)
    print(repr(ana))
    print(ana.movimientos)
    print(luis.movimientos)
    print('Cuentas creadas:', Cuenta.num_cuentas())
    for prueba in (lambda: luis.retirar(500),
        lambda: setattr(ana, 'saldo', 1_000_000),
        lambda: Cuenta(' ')):

        try:
            prueba()
        except (ValueError, AttributeError) as e:
            print(f'{type(e).__name__}: {e}')

    assert ana.saldo == 119.5 and luis.saldo == 30
