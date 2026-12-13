'''
Micro-reto 2: propiedad titular con validación y formato título

Queremos que titular se comporte como un atributo normal (c.titular),
pero pasando por validación y formateo tanto al crear el objeto como
al modificarlo después:

    - Debe ser un str y no estar vacío tras quitar espacios (not isinstance(valor, str)
     or not valor.strip() → lanza ValueError).
    - Si es válido, se guarda limpio y en formato título (valor.strip().title()),
    por ejemplo "  ana garcía  " → "Ana García".
    - Trampa clásica de @property: dentro de __init__, asigna self.titular = titular
    (no self._titular = titular) para que pase por el setter desde el primer momento;
    y dentro del setter, guarda el valor interno en self._titular para no crear un bucle
    infinito.

Tu reto: escribe la propiedad titular (getter y setter) y haz que __init__(self, titular)
la use.
'''

class Cuenta:
    _contador = 0
    def __init__(self, titular):
        Cuenta._contador += 1
        self.codigo = f"ES-{Cuenta._contador:04d}"
        self.titular = titular  # Llama automáticamente a @titular.setter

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
            raise ValueError(f"\u001B[31mERROR: {valor} no es un atributo str o está vacío\u001B[0m")
        self._titular = valor.strip().title() #_titular para no crear un bucle infinito.



if __name__ == '__main__':
    c1 = Cuenta("Ana")
    c2 = Cuenta("Luis") 
    print(c1.codigo)
    print(c2.codigo)
    c1.titular = 'pepe'
    print (c1.titular)