"""Librería para jugar al ajedrez entre dos personas en la misma terminal (hotseat).

PLANTILLA PARA EL ALUMNADO: completa los métodos marcados con TODO (1 a 8).
Ejecuta este fichero para comprobar tu código: todas las pruebas del final deben salir [OK].

Representación del tablero
--------------------------
- Para las personas, una casilla es una cadena en notación de ajedrez: 'E2', 'A8'…
- Para calcular movimientos se usan índices de una matriz 8x8: (fila, columna) de 0 a 7.
  La fila 0 es la fila 8 del tablero (arriba) y la columna 0 es la columna A.

         A  B  C  D  E  F  G  H           índices
      8  ♜  ♞  ♝  ♛  ♚  ♝  ♞  ♜   ←  fila 0
      7  ♟  ♟  ♟  ♟  ♟  ♟  ♟  ♟   ←  fila 1
      …
      1  ♖  ♘  ♗  ♕  ♔  ♗  ♘  ♖   ←  fila 7

Ficheros de una partida
-----------------------
- partida.csv: una pieza por línea -> nombre,columna,fila[,movida]
  (TN,A,8 = Torre Negra en A8). La cabecera y la columna 'movida' son opcionales.
- partida.con: contexto de la partida, una línea por dato:
      1) piezas capturadas separadas por comas (puede estar vacía)
      2) número de jugada
      3) turno ('B' o 'N')
      4) casilla en la que se puede comer al paso (opcional, vacía si no hay)

Simplificaciones: no se comprueba el jaque mate ni las tablas. La partida termina
cuando se captura un rey.
"""
import csv
from pathlib import Path

COLUMNAS = 'ABCDEFGH'
COLORES = {'B': 'BLANCAS', 'N': 'NEGRAS'}

# Direcciones (incremento de fila, incremento de columna) en índices de la matriz
ORTOGONALES = [(-1, 0), (1, 0), (0, -1), (0, 1)]       # norte, sur, oeste, este
DIAGONALES = [(-1, -1), (-1, 1), (1, -1), (1, 1)]      # noroeste, noreste, suroeste, sureste
SALTOS_CABALLO = [(-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (1, -2), (-1, 2), (1, 2)]


class MovimientoInvalido(Exception):
    """Se lanza cuando se intenta un movimiento que las reglas no permiten."""


# ------------------------------------------------------------------ coordenadas
def a_indices(casilla):
    """'E2' -> (6, 4)"""
    columna, fila = casilla[0].upper(), int(casilla[1])
    return 8 - fila, COLUMNAS.index(columna)


def a_casilla(fila, columna):
    """(6, 4) -> 'E2'"""
    return f'{COLUMNAS[columna]}{8 - fila}'


def dentro_del_tablero(fila, columna):
    return 0 <= fila < 8 and 0 <= columna < 8


def es_casilla(texto):
    """True si el texto es una casilla válida: 'e2', 'H8'…"""
    return (len(texto) == 2 and texto[0].upper() in COLUMNAS
            and texto[1] in '12345678')


def rival(color):
    return 'N' if color == 'B' else 'B'


# ------------------------------------------------------------------ piezas
class Pieza:
    """Clase base de todas las piezas.

    Cada subclase define:
        LETRA (str): letra con la que se codifica en el CSV (T, C, A, Q, K, P).
        SIMBOLOS (dict): símbolo Unicode para cada color.
        posibles_movimientos(partida): lista de casillas a las que puede ir.
    """
    LETRA = '?'
    SIMBOLOS = {'B': '?', 'N': '?'}
    _tipos = {}                     # registro LETRA -> subclase (lo rellena __init_subclass__)

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Pieza._tipos[cls.LETRA] = cls

    @classmethod
    def crear(cls, nombre, columna, fila, movida=False):
        """Fábrica: crea la pieza adecuada a partir de su nombre ('TN', 'PB'…)."""
        letra, color = nombre[0].upper(), nombre[1].upper()
        if letra not in cls._tipos:
            raise ValueError(f'Pieza desconocida: {nombre!r}')
        return cls._tipos[letra](color, columna, fila, movida)

    def __init__(self, color, columna, fila, movida=False):
        if color not in COLORES:
            raise ValueError(f"Color no válido: {color!r} (debe ser 'B' o 'N')")
        self.color = color
        self.columna = columna.upper()
        self.fila = int(fila)
        self.movida = movida            # necesario para el enroque

    # -------------------------------------------------------- propiedades
    @property
    def nombre(self):
        """Código de la pieza: 'TN', 'PB'…"""
        return self.LETRA + self.color

    @property
    def casilla(self):
        return f'{self.columna}{self.fila}'

    @property
    def indices(self):
        return a_indices(self.casilla)

    # -------------------------------------------------------- comportamiento
    def colocar(self, casilla):
        """Cambia la posición de la pieza (no comprueba nada: lo hace Partida)."""
        self.columna, self.fila = casilla[0].upper(), int(casilla[1])
        self.movida = True

    def es_enemiga(self, otra):
        return otra is not None and otra.color != self.color

    def pinta(self, ascii=False):
        """Símbolo de la pieza. En modo ASCII: mayúsculas blancas, minúsculas negras."""
        return Pieza.simbolo_de(self.nombre, ascii)

    @classmethod
    def simbolo_de(cls, nombre, ascii=False):
        """Símbolo a partir del nombre ('TN' -> '♜'). Útil para las piezas capturadas."""
        letra, color = nombre[0], nombre[1]
        if ascii:
            return letra if color == 'B' else letra.lower()
        return cls._tipos[letra].SIMBOLOS[color]

    def posibles_movimientos(self, partida):
        """Casillas a las que puede moverse la pieza. Cada subclase la implementa."""
        raise NotImplementedError

    def casillas_atacadas(self, partida):
        """Casillas que amenaza la pieza (normalmente, las mismas a las que puede moverse)."""
        return self.posibles_movimientos(partida)

    def _recorrer(self, partida, direcciones, max_pasos=7):
        """Avanza en cada dirección hasta salir del tablero, encontrar una pieza
        o agotar max_pasos. Si la pieza encontrada es enemiga, se puede capturar."""
        destinos = []
        fila_inicial, col_inicial = self.indices
        for d_fila, d_col in direcciones:
            fila, col = fila_inicial + d_fila, col_inicial + d_col
            pasos = 1
            while dentro_del_tablero(fila, col) and pasos <= max_pasos:
                casilla_ocupada = partida.tablero[fila][col]
                if casilla_ocupada is None:
                    destinos.append(a_casilla(fila, col))
                else:
                    if self.es_enemiga(casilla_ocupada):
                        destinos.append(a_casilla(fila, col))
                    break                   # no se puede saltar por encima
                fila, col = fila + d_fila, col + d_col
                pasos += 1
        return destinos

    def __str__(self):
        return f'{self.pinta()} {self.casilla}'

    def __repr__(self):
        return f'{type(self).__name__}({self.color!r}, {self.columna!r}, {self.fila})'


class Torre(Pieza):
    LETRA = 'T'
    SIMBOLOS = {'B': '♖', 'N': '♜'}

    # podría recorrer todo el tablero o chocarse con un enemigo max_pasos = 7
    def posibles_movimientos(self, partida):
        return self._recorrer(partida, ORTOGONALES) 


class Caballo(Pieza):
    LETRA = 'C'
    SIMBOLOS = {'B': '♘', 'N': '♞'}
    # Solo puede realizar saltos en el tablero y salta el enemigo o lo captura max_pasos = 1
    def posibles_movimientos(self, partida):
        # TODO 1 · El caballo salta en "L" (mira la constante SALTOS_CABALLO) y no le
        #          afectan las piezas intermedias. Pista: _recorrer() con max_pasos.
        return self._recorrer(partida, SALTOS_CABALLO, 1)


class Alfil(Pieza):
    LETRA = 'A'
    SIMBOLOS = {'B': '♗', 'N': '♝'}
    # Es otro de los que se pueden mover por el tablero con max_pasos = 7 y no puede saltar enemigos
    def posibles_movimientos(self, partida):
        # TODO 2 · El alfil se mueve en diagonal hasta encontrar una pieza.
        return self._recorrer(partida, DIAGONALES) # max_pasos = 7


class Queen(Pieza):
    LETRA = 'Q'
    SIMBOLOS = {'B': '♕', 'N': '♛'}

    # Para añadir los movimientos o posiciones de las dos listas solo hay que sumarlos.
    # Ejemplo de lista de la UD01
    def posibles_movimientos(self, partida):
        # TODO 3 · La reina se mueve como una torre y como un alfil a la vez.
        return self._recorrer(partida, ORTOGONALES + DIAGONALES) # max_pasos = 7


class King(Pieza):
    LETRA = 'K'
    SIMBOLOS = {'B': '♔', 'N': '♚'}

    # Enroques: columna de la torre, columnas que deben estar vacías,
    # columnas por las que pasa el rey (no pueden estar atacadas) y destino del rey
    ENROQUES = [('H', 'FG', 'FG', 'G'),          # enroque corto
                ('A', 'BCD', 'DC', 'C')]         # enroque largo

    def casillas_atacadas(self, partida):
        # Sin enroques: así se evita una recursión infinita al comprobar ataques
        # TODO 4 · El rey se mueve una sola casilla en cualquier dirección.
        return self._recorrer(partida, ORTOGONALES + DIAGONALES, 1) # max_pasos = 1
        # igual que la reina pero con un solo movimiento

    def posibles_movimientos(self, partida):
        return self.casillas_atacadas(partida) + self.enroques_posibles(partida)

    def enroques_posibles(self, partida):
        """Destinos del rey para los enroques permitidos.

        Requisitos: ni el rey ni la torre se han movido, no hay piezas entre ellos,
        el rey no está en jaque y no pasa por (ni llega a) una casilla atacada.
        Devuelve las casillas destino del rey para los enroques legales.

        Args:
            partida (Partida): Estado actual del tablero y consultas de ataque.

        Returns:
            list[str]: Destinos del rey (p. ej. ['C1', 'G1']).
        """

        # TODO 6 · ENROQUE. Recorre self.ENROQUES y devuelve el destino del rey de cada
        #          enroque que cumpla los requisitos. Te serán útiles: self.movida,
        #          partida.pieza_en(casilla), partida.casilla_atacada(casilla, color),
        #          isinstance(pieza, Torre) y rival(self.color).
        # intentando resolverlo, buscar un mini reto
        destino = [] # donde se van a guadar los destinos del rey, la torre en _mover_torre_del_enroque
        # obteniendo las distintos tipos de columnas a través de la lista ENROQUES  
        # Condiciones que bloquean el Enroque: si el rey se ha movido del origen y si está en jaque.
        if not self.movida and not partida.en_jaque(self.color):    
            for col_torre, cols_vacias, cols_paso, col_destino in self.ENROQUES: 
                # se obtiene la pieza de las esquinas "torre" y con el if se comprueba si es Torre
                # si es del mismo color que el Rey y si no se ha movido en la partida.
                casilla_torre = f"{col_torre}{self.fila}" #A1,A8,H1 o H8, depende de la fila del rey
                torre = partida.pieza_en(casilla_torre)
                # Se comprueba si cols_vacias están ocupadas lo que evitaría el Enroque
                estan_vacias = True
                # se comprueba si las diferentes columnas están vacías
                for letra in cols_vacias: # el tipo str como 'BCD' es iterable.
                    casilla_ocupadas = f"{letra}{self.fila}" 
                    fila, col = a_indices(casilla_ocupadas)                                  
                    ocupante = partida.tablero[fila][col]
                    if ocupante is not None: # en el momento que una esté ocupada se descarta
                        estan_vacias = False 
                        break
                # se comprueba las amenazas de cols_paso
                paso_seguro = True
                for letra in cols_paso: # el tipo str como 'BCD' es iterable.
                    casilla_amenazada = f"{letra}{self.fila}" 
                    if partida.casilla_atacada(casilla_amenazada,rival(self.color)):
                        paso_seguro = False
                        break
                # No es necesario utilizar col_destino ya que se incluye en rey_amenazado
                # Se comprueba si la pieza de las esquinas en una torre si es del mismo color,
                # si se ha movido, si las columnas del enroque están vacíos el rey no está
                # amenazado antes de añadir el destino de la torre y el rey en el enroque
                if isinstance(torre, Torre) and not torre.movida and torre.color==self.color \
                    and estan_vacias and paso_seguro:
                        destino.append(f"{col_destino}{self.fila}") # Enroque largo/corto seguro

        return destino


class Peon(Pieza):
    LETRA = 'P'
    SIMBOLOS = {'B': '♙', 'N': '♟'}
    AVANCE = {'B': -1, 'N': 1}            # las blancas suben (fila de índice decreciente)
    FILA_SALIDA = {'B': 2, 'N': 7}
    FILA_PROMOCION = {'B': 8, 'N': 1}

    def casillas_atacadas(self, partida):
        """El peón solo amenaza las dos diagonales de delante.""" 

        fila, col = self.indices
        fila += self.AVANCE[self.color]
        return [a_casilla(fila, c) for c in (col - 1, col + 1) if dentro_del_tablero(fila, c)]

    def posibles_movimientos(self, partida):
        destinos = []
        fila, col = self.indices
        avance = self.AVANCE[self.color]

        # Avance de 1 (solo si la casilla está vacía: el peón no captura de frente)
        una = fila + avance
        if dentro_del_tablero(una, col) and partida.tablero[una][col] is None:
            destinos.append(a_casilla(una, col))
            # Avance de 2 desde la fila de salida (las dos casillas deben estar vacías)
            dos = fila + 2 * avance
            if self.fila == self.FILA_SALIDA[self.color] and partida.tablero[dos][col] is None:
                destinos.append(a_casilla(dos, col))

        # TODO 5 · Capturas: el peón puede ir a cada casilla de self.casillas_atacadas()
        #          en la que haya una pieza enemiga.
    
        for casilla_atacada in self.casillas_atacadas(partida): # me da las dos posiciones diagonales 
            # se transforma a indices
            f_atacada, c_atacada = a_indices(casilla_atacada)
            # como en _recorre, se comprueba si hay una pieza en la casilla del tablero de la partida
            ocupante = partida.tablero[f_atacada][c_atacada]
            # si hay pieza en estas casillas diagonales y es enemiga del peon se añade a
            # la lista destinos la casilla_atacada junto con las de avance normal del peón.
            if ocupante is not None and self.es_enemiga(ocupante):
                destinos.append(casilla_atacada)        
        
        
        # TODO 7 · Al paso: también puede ir a la casilla partida.al_paso si es una de
        #          sus casillas atacadas.
        if partida.al_paso: # antes de recorrer las casillas atacadas de la partida
            for casilla_atacada in self.casillas_atacadas(partida):
                if casilla_atacada == partida.al_paso:
                    destinos.append(partida.al_paso)
                    break

        return destinos


# ------------------------------------------------------------------ partida
class Partida:
    """Estado de una partida: piezas, turno, jugada, capturas y casilla de captura al paso."""

    def __init__(self, piezas, jugada=1, turno='B', capturadas=None, al_paso=None):
        """
        Args:
            piezas (list[Pieza]): piezas sobre el tablero.
            jugada (int): empieza en 1 y aumenta cuando han movido las negras.
            turno (str): 'B' o 'N'.
            capturadas (list[str]): nombres de las piezas capturadas ('PN', 'AB'…).
            al_paso (str|None): casilla donde se puede capturar al paso en este turno.
        """
        self.piezas = list(piezas)
        self.jugada = jugada
        self.turno = turno
        self.capturadas = list(capturadas or [])
        self.al_paso = al_paso
        self.ganador = None                 # 'B' o 'N' cuando se captura un rey
        self.tablero = []
        self._actualizar_tablero()

    # -------------------------------------------------------- crear / cargar / guardar
    @classmethod
    def cargar(cls, ruta_csv):
        """Carga las piezas del CSV y, si existe, el contexto del fichero .con."""
        ruta_csv = Path(ruta_csv)
        piezas = cls.leer_piezas(ruta_csv)
        ruta_con = ruta_csv.with_suffix('.con')
        if not ruta_con.exists():
            return cls(piezas)                      # partida nueva
        lineas = ruta_con.read_text(encoding='utf-8').split('\n') + ['', '', '', '']
        capturadas = [p.strip() for p in lineas[0].split(',') if p.strip()]
        jugada = int(lineas[1] or 1)
        turno = lineas[2].strip() or 'B'
        al_paso = lineas[3].strip().upper() or None
        return cls(piezas, jugada, turno, capturadas, al_paso)

    def guardar(self, ruta_csv):
        """Guarda las piezas en el CSV y el contexto en el .con del mismo nombre."""
        ruta_csv = Path(ruta_csv)
        self.escribir_piezas(self.piezas, ruta_csv)
        contexto = [','.join(self.capturadas), str(self.jugada), self.turno, self.al_paso or '']
        ruta_csv.with_suffix('.con').write_text('\n'.join(contexto), encoding='utf-8')

    @staticmethod
    def leer_piezas(ruta_csv):
        """Lee las piezas de un CSV (con o sin cabecera)."""
        piezas = []
        with open(ruta_csv, encoding='utf-8', newline='') as f:
            for fila in csv.reader(f):
                if not fila or fila[0] == 'nombre':         # línea vacía o cabecera
                    continue
                nombre, columna, numero = fila[:3]
                movida = len(fila) > 3 and fila[3].strip() == '1'
                piezas.append(Pieza.crear(nombre, columna, numero, movida))
        return piezas

    @staticmethod
    def escribir_piezas(piezas, ruta_csv):
        with open(ruta_csv, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['nombre', 'columna', 'fila', 'movida'])
            for p in piezas:
                writer.writerow([p.nombre, p.columna, p.fila, int(p.movida)])

    # -------------------------------------------------------- consultas
    def _actualizar_tablero(self):
        """Reconstruye la matriz 8x8 a partir de la lista de piezas."""
        self.tablero = [[None] * 8 for _ in range(8)]
        for pieza in self.piezas:
            fila, col = pieza.indices
            self.tablero[fila][col] = pieza

    def pieza_en(self, casilla):
        fila, col = a_indices(casilla)
        return self.tablero[fila][col]

    def piezas_de(self, color):
        return [p for p in self.piezas if p.color == color]

    def casilla_atacada(self, casilla, por_color):
        """True si alguna pieza de por_color amenaza la casilla."""
        return any(casilla in p.casillas_atacadas(self) for p in self.piezas_de(por_color))

    def en_jaque(self, color):
        rey = next((p for p in self.piezas_de(color) if isinstance(p, King)), None)
        return rey is not None and self.casilla_atacada(rey.casilla, rival(color))

    def movimientos_de(self, casilla):
        """Destinos posibles de la pieza de esa casilla (lista vacía si no hay pieza)."""
        pieza = self.pieza_en(casilla)
        return sorted(pieza.posibles_movimientos(self)) if pieza else []

    def es_promocion(self, origen, destino):
        pieza = self.pieza_en(origen)
        return isinstance(pieza, Peon) and int(destino[1]) == Peon.FILA_PROMOCION[pieza.color]

    @property
    def terminada(self):
        return self.ganador is not None

    # -------------------------------------------------------- mover
    def mover(self, origen, destino, promocion='Q'):
        """Realiza un movimiento completo y pasa el turno.

        Args:
            origen, destino (str): casillas en notación de ajedrez ('E2', 'E4').
            promocion (str): pieza elegida si un peón promociona ('Q', 'T', 'A', 'C').
        Returns:
            Pieza|None: la pieza capturada, si la hay.
        Raises:
            MovimientoInvalido: si el movimiento no está permitido.
        """
        origen, destino = origen.upper(), destino.upper()
        pieza = self._validar(origen, destino)

        capturada = self._capturar(pieza, destino)
        if isinstance(pieza, King) and abs(COLUMNAS.index(destino[0]) - COLUMNAS.index(origen[0])) == 2:
            self._mover_torre_del_enroque(destino)
        self._actualizar_al_paso(pieza, origen, destino)
        pieza.colocar(destino)
        if isinstance(pieza, Peon) and pieza.fila == Peon.FILA_PROMOCION[pieza.color]:
            self._promocionar(pieza, promocion)

        self._pasar_turno()
        self._actualizar_tablero()
        return capturada

    def _validar(self, origen, destino):
        if self.terminada:
            raise MovimientoInvalido('La partida ha terminado')
        pieza = self.pieza_en(origen)
        if pieza is None:
            raise MovimientoInvalido(f'No hay ninguna pieza en {origen}')
        if pieza.color != self.turno:
            raise MovimientoInvalido(f'La pieza de {origen} no es de las {COLORES[self.turno]}')
        if destino not in pieza.posibles_movimientos(self):
            raise MovimientoInvalido(f'{pieza} no puede moverse a {destino}')
        return pieza

    def _capturar(self, pieza, destino):
        """Retira la pieza capturada (también al paso) y la apunta en capturadas."""
        capturada = self.pieza_en(destino)
        # TODO 7 · Al paso: si un peón va a la casilla self.al_paso (que está vacía), la
        #          pieza capturada es el peón que tiene al lado: columna del destino y
        #          fila en la que está ahora el peón que captura.

        # si no existe una pieza en destino, la pieza es un Peon, al_paso no es None
        # y el destino coincide con la casilla de al_paso normalizado a mayúsculas
        if capturada is None and isinstance(pieza, Peon) and self.al_paso is not None \
                and destino.upper() == self.al_paso.upper():
            # a partir de la casilla destino se obtiene la columna a capturar
            col_rival = destino[0] # se obtiene la columna rival de la casilla destino
            fila_rival = pieza.fila # se obtiene la fila rival de la fila de la casilla actual
            casilla_rival = f"{col_rival}{fila_rival}"
            peon_rival = self.pieza_en(casilla_rival)
            # se podría utilizar tb self.tablero[col_indice][fila_indice]
            # Se confirmar que peon_rival existe, es Peon y es enemiga
            if peon_rival is not None and isinstance(peon_rival, Peon) and peon_rival.es_enemiga(pieza):
                self.piezas.remove(peon_rival) # se elimina el peon rival
                self.capturadas.append(peon_rival.nombre) # se registra el nombre del peon rival
                return peon_rival # lo devuelve y sale del método
        # En caso de ser cualquier otra pieza
        if capturada is None:
            return None
        self.piezas.remove(capturada)
        self.capturadas.append(capturada.nombre)
        if isinstance(capturada, King):
            self.ganador = pieza.color
        return capturada

    def _mover_torre_del_enroque(self, destino_rey):
        """Recoloca la torre correspondiente tras un enroque del rey.

        Args:
            destino_rey (str): Casilla final del rey (p. ej. 'G1' o 'C8').
        """
        # TODO 6 · ENROQUE. Si el rey va a la columna G, la torre de H pasa a F;
        #          si va a la columna C, la torre de A pasa a D.
        fila_torre = destino_rey[1]            
        if destino_rey[0] == 'G':
            col_origen = 'H'
            col_destino = 'F'
        elif destino_rey[0] == 'C':
            col_origen = 'A'
            col_destino='D'
        origen_torre = f"{col_origen}{fila_torre}"
        destino_torre = f"{col_destino}{fila_torre}" 
        torre = self.pieza_en(origen_torre)
        if torre is not None: # para asegurarse de que esta la torre en origen
            torre.colocar(destino_torre)
                

    def _actualizar_al_paso(self, pieza, origen, destino):
        """Si un peón avanza dos casillas, la casilla que salta se puede capturar al paso
        solo en el turno siguiente."""
        self.al_paso = None
        # TODO 7 · Si la pieza es un peón que avanza dos filas, guarda en self.al_paso
        #          la casilla que se ha saltado (E2 -> E4 deja al_paso = 'E3').
        # A partir del origen y destino de la pieza se obtiene las filas y columnas del peón
        origen_peon, destino_peon = origen.upper(), destino.upper()
        f_origen_peon, f_destino_peon = int(destino_peon[1]), int(origen_peon[1])
        c_origen_peon, c_destino_peon = origen_peon[0], destino_peon[0] 

        # se comprueba si la pieza es un peon, si se ha movido en la misma columna y si ha
        # realizado un salto de 2 casillas
        if isinstance(pieza, Peon) and c_origen_peon == c_destino_peon \
                and abs( f_origen_peon - f_destino_peon) == 2:
            f_intermedia_peon = int((f_origen_peon + f_destino_peon)/2) # para evitar el float de la division = D6.0
            self.al_paso = f"{c_destino_peon}{f_intermedia_peon}"

        

    def _promocionar(self, peon, letra):
        # TODO 8 · PROMOCIÓN. Si la letra no es Q, T, A o C, lanza MovimientoInvalido.
        #          Crea la nueva pieza con Pieza.crear(...) en la casilla del peón y
        #          sustituye al peón por ella en self.piezas.
        letras_promocion = ['Q', 'T', 'A', 'C']
        if letra.upper() not in letras_promocion:
            raise MovimientoInvalido(f'{letra} no se encuentra entre las letras para promocionar {letras_promocion}.')
        nombre = f"{letra.upper()}{peon.color}"
        # Se necesita casilla del peon
        fila = peon.fila 
        columna = peon.columna
        # Se crea una nueva pieza que hay que sustituir por el peón
        nueva_pieza = Pieza.crear(nombre,columna, fila, peon.movida)
        # Se recorre la lista de piezas para encontrar a peon y sustituirlo por la nueva pieza
        # aunque se podía utilizar remove + append, se ha querido utilizar la opción por posición actual
        for i, pieza in enumerate(self.piezas):
            if pieza == peon:
                pieza[i] = nueva_pieza


    def _pasar_turno(self):
        if self.turno == 'N':
            self.jugada += 1
        self.turno = rival(self.turno)

    # -------------------------------------------------------- dibujar
    def dibujar(self, ascii=False):
        """Devuelve el tablero como texto. Las casillas vacías se marcan con '·'."""
        lineas = ['    A  B  C  D  E  F  G  H', '']
        for fila in range(8):
            celdas = [p.pinta(ascii) if p else '·' for p in self.tablero[fila]]
            lineas.append(f'{8 - fila}   ' + '  '.join(celdas) + f'   {8 - fila}')
        lineas += ['', '    A  B  C  D  E  F  G  H']
        return '\n'.join(lineas)

    def __str__(self):
        return self.dibujar()


# ------------------------------------------------------------------ pruebas
if __name__ == '__main__':

    def montar(*codigos, **contexto):
        """Monta una partida a partir de códigos como 'KBE1' (Rey Blanco en E1)."""
        return Partida([Pieza.crear(c[:2], c[2], c[3]) for c in codigos], **contexto)

    def prueba(descripcion, obtenido, esperado):
        estado = 'OK   ' if obtenido == esperado else 'FALLA'
        print(f'[{estado}] {descripcion}')
        if obtenido != esperado:
            print(f'        esperado: {esperado}\n        obtenido: {obtenido}')

    def movimientos_basicos():  # TODO 1-5
        p = Partida.cargar('partida.csv')
        prueba('Torre A1 bloqueada al empezar', p.movimientos_de('A1'), [])
        prueba('Caballo B1 al empezar', p.movimientos_de('B1'), ['A3', 'C3'])
        prueba('Peón E2 al empezar', p.movimientos_de('E2'), ['E3', 'E4'])
        p = montar('TBD4', 'PND7', 'PBD2')
        prueba('Torre en D4', p.movimientos_de('D4'),
               sorted(['D5', 'D6', 'D7', 'D3', 'C4', 'B4', 'A4', 'E4', 'F4', 'G4', 'H4']))
        p = montar('CBG1', 'PBE2')
        prueba('Caballo G1 con E2 ocupada', p.movimientos_de('G1'), ['F3', 'H3'])
        p = montar('ABC1', 'PBD2', 'PNA3')
        prueba('Alfil C1 (bloqueado a la derecha, captura en A3)', p.movimientos_de('C1'), ['A3', 'B2'])
        p = montar('QBD1', 'PBD2', 'PBE2', 'PNC2')
        prueba('Reina D1 (captura en C2)', p.movimientos_de('D1'),
               sorted(['C1', 'B1', 'A1', 'E1', 'F1', 'G1', 'H1', 'C2']))
        p = montar('KBA1')
        prueba('Rey en la esquina A1', p.movimientos_de('A1'), ['A2', 'B1', 'B2'])
        p = montar('PBE4', 'PND5', 'PNE5', 'PBF5')
        prueba('Peón E4: bloqueado de frente, captura en D5', p.movimientos_de('E4'), ['D5'])

    def turnos_y_capturas():
        p = Partida.cargar('partida.csv')
        for origen, destino in [('E2', 'E4'), ('D7', 'D5'), ('E4', 'D5')]:
            p.mover(origen, destino)
        prueba('Turno y jugada tras 3 movimientos', (p.turno, p.jugada), ('N', 2))
        prueba('Piezas capturadas', p.capturadas, ['PN'])
        try:
            p.mover('D5', 'D6')
            prueba('No se puede mover una pieza del rival', 'sin error', 'MovimientoInvalido')
        except MovimientoInvalido:
            prueba('No se puede mover una pieza del rival', True, True)

    def enroque():  # TODO 6
        p = montar('KBE1', 'TBA1', 'TBH1', 'KNE8')
        prueba('Enroques posibles', sorted(p.pieza_en('E1').enroques_posibles(p)), ['C1', 'G1'])
        p.mover('E1', 'G1')
        prueba('Enroque corto: rey en G1 y torre en F1',
               (repr(p.pieza_en('G1')), repr(p.pieza_en('F1'))),
               ("King('B', 'G', 1)", "Torre('B', 'F', 1)"))
        p = montar('KBE1', 'TBH1', 'KNE8', 'TNF8')
        prueba('No se enroca pasando por una casilla atacada', p.pieza_en('E1').enroques_posibles(p), [])
        p = montar('KBE1', 'TBH1', 'KNA8', 'TNE7')
        prueba('No se enroca estando en jaque', p.pieza_en('E1').enroques_posibles(p), [])

    def al_paso():  # TODO 7
        p = montar('KBE1', 'KNE8', 'PBE5', 'PND7', turno='N')
        p.mover('D7', 'D5')
        prueba('Casilla al paso tras el avance doble', p.al_paso, 'D6')
        prueba('El peón E5 puede comer al paso', 'D6' in p.movimientos_de('E5'), True)
        p.mover('E5', 'D6')
        prueba('El peón D5 ha sido capturado al paso', (p.pieza_en('D5'), p.capturadas), (None, ['PN']))

    def promocion():  # TODO 8
        p = montar('KBE1', 'KNE8', 'PBA7')
        prueba('Detecta la promoción', p.es_promocion('A7', 'A8'), True)
        p.mover('A7', 'A8', promocion='C')
        prueba('Peón promocionado a caballo', repr(p.pieza_en('A8')), "Caballo('B', 'A', 8)")

    def jaque_y_final():
        p = montar('KBE1', 'KNE2')
        prueba('El rey blanco está en jaque', p.en_jaque('B'), True)
        p.mover('E1', 'E2')
        prueba('Capturar el rey termina la partida', (p.terminada, p.ganador), (True, 'B'))

    def guardar_y_cargar():
        p = Partida.cargar('partida_a_medias.csv')     # jugada 3, turno de las negras
        p.mover('D7', 'D5')
        p.guardar('prueba_guardado.csv')
        q = Partida.cargar('prueba_guardado.csv')
        prueba('Guardar y cargar conserva el estado',
               (q.dibujar(), q.jugada, q.turno, q.capturadas, q.al_paso),
               (p.dibujar(), p.jugada, p.turno, p.capturadas, p.al_paso))
        for extension in ('.csv', '.con'):
            Path('prueba_guardado' + extension).unlink()

    print(Partida.cargar('partida.csv'), '\n')
    for bloque in (movimientos_basicos, turnos_y_capturas, enroque, al_paso,
                   promocion, jaque_y_final, guardar_y_cargar):
        print(f'--- {bloque.__name__}')
        try:
            bloque()
        except Exception as e:          # un fallo no impide ejecutar el resto de pruebas
            print(f'[ERROR] {type(e).__name__}: {e}')
