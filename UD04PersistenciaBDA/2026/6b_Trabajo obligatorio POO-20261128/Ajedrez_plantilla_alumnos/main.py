"""Partida de ajedrez entre dos personas en la misma terminal (hotseat).

PLANTILLA PARA EL ALUMNADO. El programa ya funciona:
    - Menú: abrir partida, guardar partida, mover pieza, ver piezas capturadas y salir.
    - Gestiona la jugada y el turno (lo hace la clase Partida al mover).
    - Tras cada movimiento muestra el tablero y vuelve al menú.

Mejóralo con lo que quieras (2 puntos). Tienes ideas en el enunciado.
"""
from ajedrez_hxh import COLORES, MovimientoInvalido, Partida, Pieza, es_casilla

MENU = {
    '1': 'Abrir partida',
    '2': 'Guardar partida',
    '3': 'Mover pieza',
    '4': 'Ver piezas capturadas',
    '0': 'Salir',
}


# ------------------------------------------------------------------ entrada de datos
def pedir_opcion():
    print()
    for clave, texto in MENU.items():
        print(f'  {clave}) {texto}')
    opcion = input('Escoge opción: ').strip()
    while opcion not in MENU:
        opcion = input(f'Escoge una opción válida ({", ".join(MENU)}): ').strip()
    return opcion


def pedir_casilla(mensaje):
    """Pide una casilla como 'E2'. Devuelve None si se pulsa INTRO (cancelar)."""
    while True:
        texto = input(f'{mensaje} (p. ej. E2, INTRO para cancelar): ').strip().upper()
        if texto == '' or es_casilla(texto):
            return texto or None
        print('Casilla no válida: una letra de A a H y un número de 1 a 8.')


# ------------------------------------------------------------------ acciones del menú
def abrir_partida():
    ruta = input('Fichero de la partida (INTRO para nueva partida "partida.csv"): ').strip()
    try:
        return Partida.cargar(ruta or 'partida.csv')
    except FileNotFoundError:
        print(f'No se encuentra el fichero {ruta!r}.')
    except (ValueError, IndexError) as e:
        print(f'El fichero no tiene un formato correcto: {e}')
    return None


def guardar_partida(partida):
    ruta = input('Fichero donde guardar (INTRO para "partida_saved.csv"): ').strip()
    ruta = ruta or 'partida_saved.csv'
    try:
        partida.guardar(ruta)
        print(f'Partida guardada en {ruta} (y su contexto en el fichero .con).')
    except OSError as e:
        print(f'No se ha podido guardar: {e}')


def mostrar_estado(partida):
    print(f'\nJugada: {partida.jugada} | Turno: {COLORES[partida.turno]}\n')
    print(partida)
    if partida.terminada:
        print(f'\n*** ¡HAN GANADO LAS {COLORES[partida.ganador]}! Abre una partida para volver a jugar. ***')


def jugar_turno(partida):
    """Pide origen y destino hasta realizar un movimiento válido.
    Devuelve True si se ha movido una pieza y False si se cancela."""
    print(f'\nMueven las {COLORES[partida.turno]}')
    while True:
        origen = pedir_casilla('Casilla de la pieza a mover')
        if origen is None:
            return False
        destino = pedir_casilla('Casilla de destino')
        if destino is None:
            continue                            # volver a elegir pieza
        try:
            capturada = partida.mover(origen, destino)
        except MovimientoInvalido as e:
            print(f'Movimiento no permitido: {e}')
            continue
        if capturada:
            print(f'¡Se ha capturado {capturada}!')
        return True


# ------------------------------------------------------------------ programa principal
def main():
    partida = None
    print('\n*** AJEDREZ HUMANO vs. HUMANO ***')

    while (opcion := pedir_opcion()) != '0':
        if opcion == '1':
            partida = abrir_partida() or partida
            if partida:
                mostrar_estado(partida)
            continue
        if partida is None:
            print('Todavía no hay una partida abierta. Escoge la opción 1.')
            continue

        if opcion == '2':
            guardar_partida(partida)
        elif opcion == '3':
            if partida.terminada:
                print('La partida ha terminado. Abre una nueva con la opción 1.')
            elif jugar_turno(partida):
                mostrar_estado(partida)
        elif opcion == '4':
            simbolos = [Pieza.simbolo_de(nombre) for nombre in partida.capturadas]
            print('Piezas capturadas:', ' '.join(simbolos) or 'ninguna')

    print('¡GRACIAS POR JUGAR!')


if __name__ == '__main__':
    main()
