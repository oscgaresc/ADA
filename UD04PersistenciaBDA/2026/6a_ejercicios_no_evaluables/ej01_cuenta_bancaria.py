'''
Crea la clase CuentaBancaria que cumpla estos requisitos:
1. Un atributo de clase cuenta las cuentas creadas. Cada cuenta recibe un número correlativo con el
formato ES-0001 , ES-0002 ...
2. __init__(titular, saldo_inicial=0) . Si el saldo inicial es negativo → ValueError .
3. titular es una propiedad con setter: debe ser una cadena no vacía (si no, ValueError ) y se guarda
con formato título ( 'ana garcía' → 'Ana García' ).
4. saldo es una propiedad de solo lectura.
5. Cada cuenta guarda su propia lista movimientos con tuplas (tipo, cantidad) : 'apertura' ,
'ingreso' y 'retirada' .
6. Métodos ingresar(cantidad) y retirar(cantidad) . Cantidades no positivas o saldo insuficiente →
ValueError .
7. transferir(destino, cantidad) : retira la cantidad más una comisión de 0,50 € (constante de clase
COMISION_TRANSFERENCIA ) y la ingresa en destino . Si destino no es una CuentaBancaria →
TypeError .
8. Método de clase num_cuentas() .
9. __str__ → ES-0001 · Ana García · 119.50 € y __repr__ → CuentaBancaria('Ana García',
119.5) .
'''

class CuentaBancaria:
    '''Cuenta bancaria con número correlativo y registro de movimientos'''
    # variables de la clase
    _num_cuentas = 0
    COMISION_TRANSFERENCIA = 0.50 

    def __init__(self, nom_usuario, saldo_inicio=0):
        if saldo_inicio < 0:
            raise ValueError("\u001B[31mERROR: El saldo inicial no puede ser negativo\u001B[0m")
        CuentaBancaria._num_cuentas += 1 # cambiando el valor de la variable de la clase, almacenando el contador
        self.nom_usuario = nom_usuario
        self.codigo_cuenta = f'ES-{CuentaBancaria._num_cuentas:04d}' # rellena con 0
        self._saldo = float(saldo_inicio)
        self.movimientos = [] # Lista de tuplas que almacenará en cada cuenta (tipo, cantidad)
        if saldo_inicio: # se almacena el saldo de inicio si se añade
            self.movimientos.append(('apertura', saldo_inicio))

    # ------------------------ properties ---------------------------
    @property #propiedad de solo lectura sin setter ni deleter
    def saldo(self):
        """Saldo actual (solo lectura)"""
        return self._saldo

    @property #propiedad modificable con setter pero no se puede borrar, sin deleter
    def titular(self):
        """Titular actual"""
        return self.nom_usuario
    
    @titular.setter
    def titular(self, valor):
        """
        Modifica el titular actual
        
        Args:
            valor(str): nombre del nuevo propietario de la cuenta.
        
        Raises:
            ValueError: Si el valor no es un str o está vacío.
        """
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("\u001B[31mERROR: El titular debe ser una cadena no vacía\u001B[0m")
        self.nom_usuario = valor.strip().title()    

    # ------------------------------- Methods ---------------------------
    def ingresar(self, cantidad):
        '''
        Ingresa una cantidad del saldo de la cuenta bancaria objeto.

        Args:
            cantidad(float): dinero a ingresar de la cuenta objeto.
        
        Raises:
            ValueError: Si la cantidad es negativa o 0.
        '''
        if cantidad <= 0:
            raise ValueError(f"\u001B[31mERROR: {cantidad} € debe ser positiva\u001B[0m")
        self._saldo += cantidad
        self.movimientos.append(('ingreso', cantidad))

    def retirar(self, cantidad):
        '''
        Retira una cantidad del saldo de la cuenta bancaria objeto.

        Args:
            cantidad(float): dinero a retirar de la cuenta objeto.
        
        Raises:
            ValueError: Si la cantidad es negativa o 0.
            ValueError: Si la cantidad es mayor que el saldo de la cuenta bancaria objeto.

        '''
        if cantidad <= 0:
            raise ValueError(f"\u001B[31mERROR: {cantidad} € debe ser positiva\u001B[0m")
        if self._saldo < cantidad:
            raise ValueError(f"\u001B[31mERROR: No es posible retirar {cantidad} €, no tienes saldo suficiente\u001B[0m")
            
        self._saldo -= cantidad
        self.movimientos.append(('retirada', cantidad))

    def transferir(self, destino, cantidad):
        '''
        Tranfiere una cantidad desde la cuenta bancaria del objeto hasta otra cuenta bancaria de otro objeto destino

        Args:
            destino(CuentaBancaria): La cuenta bancaria a la que realizar una transferencia
            cantidad(float): dinero a transferir a la cuenta destino.
        
        Raises:
            TypeError: Si el objeto destino no es de la clase CuentaBancaria.
        '''
        if not isinstance(destino, CuentaBancaria):
            raise TypeError(f"\u001B[31mERROR: {destino} no exite como cuenta bancaria\u001B[0m")
        self.retirar(cantidad + self.COMISION_TRANSFERENCIA)
        destino.ingresar(cantidad) # cuidado con destino._saldo que está protegido

    # Contructores alternativos con @classmethod
    @classmethod
    def num_cuentas(cls):
        '''
        Método que obtiene la cantidad de cuentas almacenadas en la clase
        '''
        return cls._num_cuentas
    # operaciones básicas de una clase a través de sus métodos básicos
    def __str__(self):
        return f'{self.codigo_cuenta} . {self.nom_usuario} . {self._saldo} €'
    def __repr__(self):
        return f'CuentaBancaria({self.nom_usuario!r}, {self._saldo})'
            
    

if __name__== '__main__':
    ana = CuentaBancaria('ana garcía', 100)
    luis = CuentaBancaria('Luis Pérez')
    ana.ingresar(50)
    ana.transferir(luis, 30)
    print(ana)
    print(luis)
    print(repr(ana))
    print(ana.movimientos)
    print(luis.movimientos)
    print(luis)
    print('Cuentas creadas:', CuentaBancaria.num_cuentas())
    for prueba in (lambda: luis.retirar(500),
                    lambda: setattr(ana, 'saldo', 1_000_000),
                    lambda: CuentaBancaria(' ')):
        try:
            prueba()
        except (ValueError, AttributeError) as e:
            print(f'{type(e).__name__}: {e}')

    assert ana.saldo == 119.5 and luis.saldo == 30