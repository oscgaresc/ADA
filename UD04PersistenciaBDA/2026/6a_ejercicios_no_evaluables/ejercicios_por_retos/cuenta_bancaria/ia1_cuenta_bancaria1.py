'''
Micro-reto 1: atributo de clase, formato correlativo y @classmethod

Antes de meter propiedades, validaciones o transferencias, vamos a aislar solo esto:

    - Un atributo de clase que cuente cuántas cuentas se han creado (por ejemplo _contador = 0).
    - Al crear una cuenta en __init__(self, titular), se incrementa en 1 y se genera un
    número como "ES-0001", "ES-0002" (pista: en Python, f"ES-{numero:04d}" rellena con
    ceros a la izquierda hasta 4 dígitos).
    - Un @classmethod num_cuentas(cls) que devuelva el contador actual.

Tu reto: escribe solo ese esqueleto mínimo de CuentaBancaria y pruébalo creando dos cuentas
y llamando a CuentaBancaria.num_cuentas().
'''

class Cuenta:
    '''Cuenta bancaria con número correlativo y registro de movimientos'''
    _contador = 0
    def __init__(self, titular):
        Cuenta._contador += 1
        self.codigo = f"ES-{Cuenta._contador:04d}"
        self.titular = titular

    @classmethod
    def num_cuentas(cls):
        return cls._contador

if __name__ == '__main__':
    c1 = Cuenta("Ana")
    c2 = Cuenta("Luis") 
    print(c1.codigo)
    print(c2.codigo)