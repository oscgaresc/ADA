'''
Base de datos de una biblioteca ★★ ★ ★
sqlite3 DDL con restricciones executescript / executemany JOIN GROUP BY / HAVING
subconsultas 📄 ej01_biblioteca.py
Crea el módulo ej01_biblioteca.py (lo reutilizarás en los ejercicios siguientes) con
una función crear_bd(ruta='biblioteca.db') que cree estas tablas, inserte los datos
de ejemplo y devuelva la conexión abierta

Tabla     | Columnas y restricciones
--------------------------------------------------------------------------------------
autores   | id PK · nombre NOT NULL · nacionalidad
libros    | id PK · titulo NOT NULL · anyo (>0) · genero · disponibles (ejemplares en
             estantería, >= 0, por defecto 1) · autor_id FK NOT NULL
socios    | id PK · nombre NOT NULL · email UNIQUE NOT NULL
prestamos | id PK · libro_id FK · socio_id FK · fecha_prestamo (por defecto, hoy) ·
            fecha_devolucion (NULL = no devuelto)
--------------------------------------------------------------------------------------

Datos: 5 autores, 8 libros, 3 socios y 5 préstamos (cópialos de la salida esperada o
invéntalos). Después, escribe y ejecuta estas consultas mostrando también los nombres
de las columnas (cursor.description):
a) Libros con su autor, ordenados por año.
b) Número de libros y ejemplares disponibles por autor (incluidos los autores sin libros).
c) Autores con más de un libro.
d) Préstamos pendientes de devolver: socio, título y fecha.
e) Libros que nunca se han prestado.
f) Títulos de los autores de un país recibido como parámetro.
g) Comprueba que funcionan las restricciones: clave ajena inexistente, email repetido y disponibles
negativo deben lanzar IntegrityError .


Minireto 1.4 · Pruebas de IntegrityError (g))

Envuelve cada inserción inválida en su propio try ... except sqlite3.IntegrityError as e:
(si no, un fallo puede dejarte la transacción en un estado raro para la siguiente prueba):

autor_id inexistente
email repetido
disponibles = -1

Los puntos exactos donde saltan sqlite3.IntegrityError son:

- UNIQUE: socios.email
- NOT NULL: autores.nombre, libros.titulo, libros.disponibles, libros.autor_id,
socios.nombre, socios.email, prestamos.libro_id, prestamos.socio_id
- CHECK: libros.anyo > 0 y libros.disponibles >= 0
- FOREIGN KEY: libros.autor_id -> autores(id), prestamos.libro_id -> libros(id) y
prestamos.socio_id -> socios(id) (siempre con PRAGMA foreign_keys = ON;)

'''

import sqlite3

# método para crear la base de datos biblioteca con las tablas e inserts indicados
def crear_bd(ruta='biblioteca.db'):
    # Creando la conexión a la base de datos
    return sqlite3.connect(ruta)

def crear_tablas(con):
    # Creando el cursor
    cur = con.cursor()
    # 1. Activando FK (es diferente a añadirla en cada execute)
    con.execute('PRAGMA foreign_keys = ON')
    try:
        # eliminando tablas y mostrando mensaje en caso que no exista base de datos
        # Hay alternativa con un for con una tupla pero así es más visual
        cur.execute('DROP TABLE prestamos') # cambiando el orden por las FK
        cur.execute('DROP TABLE socios')
        cur.execute('DROP TABLE libros')
        cur.execute('DROP TABLE autores')
    except Exception:
        print('No data on the database')

    # Creando tablas con execute()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS autores (id INTEGER PRIMARY KEY,
                                    nombre TEXT NOT NULL,
                                    nacionalidad TEXT)
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS libros (id INTEGER PRIMARY KEY,
                                    titulo TEXT NOT NULL,
                                    anyo INTEGER CHECK (ANYO > 0),
                                    genero TEXT,
                                    disponibles INTEGER NOT NULL DEFAULT 1 CHECK (disponibles >= 0),
                                    autor_id INTEGER NOT NULL REFERENCES autores(id))
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS socios (id INTEGER PRIMARY KEY,
                                    nombre TEXT NOT NULL,
                                    email TEXT NOT NULL UNIQUE)
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS prestamos (id INTEGER PRIMARY KEY,
                                    libro_id INTEGER NOT NULL REFERENCES libros(id),
                                    socio_id INTEGER NOT NULL REFERENCES socios(id),
                                    fecha_prestamo TEXT DEFAULT (CURRENT_DATE),
                                    fecha_devolucion TEXT)
    ''')

    con.commit()

def insertar_datos(con):
    # Creando el cursor
    cur = con.cursor()    
    # Insertando 5 autores, 8 libros, 3 socios y 5 préstamo
    # 
    ins_autores = '''INSERT INTO autores (nombre, nacionalidad) VALUES(?, ?)'''
    lista_autores = [
        # (nombre, nacionalidad)
        ('Miguel de Cervantes', 'Española'),
        ('Carmen Laforet', 'Española'),
        ('Julio Cortázar', 'Argentina'),
        ('Gabriel García Márquez', 'Colombiana'),
        ('Isabel Allende', 'Chilena')
    ]
    ins_libros = '''INSERT INTO libros (titulo, anyo, genero, disponibles, autor_id) VALUES(?, ?, ?, ?, ?)'''
    lista_libros = [
        # (titulo, anyo, genero, disponibles, autor_id)
        ('Don Quijote de la Mancha', 1605, 'Novela', 3, 1),
        ('Novelas ejemplares', 1613, 'Narrativa', 1, 1),
        ('Nada', 1945, 'Novela', 1, 2),
        ('Rayuela', 1963, 'Novela', 0, 3),
        ('Cien años de soledad', 1967, 'Realismo mágico', 2, 4),
        ('Crónica de una muerte anunciada', 1981, 'Novela', 1, 4),
        ('La casa de los espíritus', 1982, 'Novela', 0, 5),
        ('El amor en los tiempos del cólera', 1985, 'Novela', 1, 4),
    ]
    ins_socios = '''INSERT INTO socios (nombre, email) VALUES(?, ?)'''
    lista_socios = [
        # (nombre, email)
        ('Ana García', 'ana.garcia@ejemplo.com'),
        ('Luis Pérez', 'luis.perez@ejemplo.com'),
        ('Marta Ruiz', 'marta.ruiz@ejemplo.com'),
    ]
    ins_prestamos = '''INSERT INTO prestamos (libro_id, socio_id, fecha_prestamo, fecha_devolucion) VALUES(?, ?, ?, ?)'''
    lista_prestamos = [
        # (libro_id, socio_id, fecha_prestamo, fecha_devolucion)
        (5, 1, '2026-10-20', None),        # Ana García - Cien años de soledad (pendiente)
        (5, 2, '2026-10-22', None),        # Luis Pérez - Cien años de soledad (pendiente)
        (7, 3, '2026-11-02', None),        # Marta Ruiz - La casa de los espíritus (pendiente)
        (1, 1, '2026-09-01', '2026-09-15'),  # Devuelto
        (7, 2, '2026-09-10', '2026-09-25'),  # Devuelto
    ]

    cur.executemany(ins_autores, lista_autores)
    cur.executemany(ins_libros, lista_libros)
    cur.executemany(ins_socios, lista_socios)
    cur.executemany(ins_prestamos, lista_prestamos)

    con.commit()
    return con

def probar_integridad(con)-> None:
    # La conexión ya está abierta desde el inicio
    # Se obtiene el primer email de la lista de socios para realizar la prueba.
    fila_email = con.execute("SELECT email FROM socios LIMIT 1").fetchone()
    email_existente = fila_email[0] if fila_email else "ana@ejemplo.com"

    # lista de tuplas con las pruebas
    pruebas = [
        (
            "UNIQUE en socios.email",
            "INSERT INTO socios (nombre, email) VALUES(?, ?)",
            ("Socio duplicado", email_existente),
        ),
        (
            "NOT NULL en autores.nombre",
            "INSERT INTO autores (nombre, nacionalidad) VALUES(?, ?)",
            (None, "Española"),
        ),
        (
            "CHECK en libros.disponibles (>= 0)",
            "INSERT INTO libros (titulo, anyo, genero, disponibles, autor_id) VALUES(?, ?, ?, ?, ?)",
            ("Libro Stock Negativo", 2020, "Novela", -1, 1),
        ),
        (
            "CHECK en libros.anyo (> 0)",
            "INSERT INTO libros (titulo, anyo, genero, disponibles, autor_id) VALUES (?, ?, ?, ?, ?)",
            ("Libro Año Inválido", 0, "Novela", 1, 1),
        ),
        (
            "FOREIGN KEY en libros.autor_id",
            "INSERT INTO libros (titulo, anyo, genero, disponibles, autor_id) VALUES (?, ?, ?, ?, ?)",
            ("Libro Sin Autor", 2020, "Novela", 1, 99999),
        ),
        (
            "FOREIGN KEY en prestamos.libro_id",
            "INSERT INTO prestamos (libro_id, socio_id, fecha_prestamo) VALUES (?, ?, ?)",
            (99999, 1, "2026-11-10"),
        ),
    ]
    # Se realizan las pruebas de seguridad de la base de datos.
    for nombre_prueba, ins_sql, parametros in pruebas:
        try:
            with con:
                con.execute(ins_sql, parametros)
            print(f"[ERROR] {nombre_prueba}: no se lanzó IntegrityError")
        except sqlite3.IntegrityError as exc:
            print(f"[OK]    {nombre_prueba}: {exc}")

if __name__ == '__main__':
    con = crear_bd('biblioteca.db') # Se crea la base de datos biblioteca.db
    crear_tablas(con) # se crea las tablas
    insertar_datos(con) # se añaden los datos solicitados
    cur = con.cursor() # obtenemos una instancia de sqlite3.Cursor
    #---------------------------------------------------------
    #          CONSULTAS DE LA BIBLIOTECA
    #---------------------------------------------------------
    # Se realiza consultas mostrando los nombres de las columnas
    # a) Libros con su autor, ordenados por año
    sel_libros = '''
        SELECT l.titulo, a.nombre, l.anyo 
        FROM libros l, autores a 
        WHERE l.autor_id = a.id 
        ORDER BY l.anyo DESC
    '''
    # Se ejecuta la consulta SQL
    cur.execute(sel_libros)
    # obteniendo las cabeceras con cur.description y recogiendo el valor de la posición 0
    columnas = [cabecera[0] for cabecera in cur.description]
    # cabeceras = " | ".join(cabecera[0] for cabecera in cur.description) 
    # print(cabeceras)
    # Se obtienen la jarra de datos filas
    filas = cur.fetchall()
    print('\na) Libros con su autor, ordenados por año:')
    print('---------------------------------------------------------------------')
    print(f"| {columnas[0]:^33} | {columnas[1]:^22} | {columnas[2]:^4} |")
    print('---------------------------------------------------------------------')
    for fila in filas:
        print(f"| {fila[0]:<33} | {fila[1]:<22} | {fila[2]:>4} |")
    print('---------------------------------------------------------------------')

    # info = '\n'.join(' | '.join(map(str, r)) for r in filas) 
    # print(f'a) Libros con su autor, ordenados por año:\n'\
    #       f'titulo | autor | anyo\n{info}')

    # b) Número de libros y ejemplares disponibles por autor 
        # 1. FROM / JOIN (se arma el conjunto base)
        # 2. WHERE (filtra filas antes de agrupar)
        # 3. GROUP BY (agrupa)
        # 4. HAVING (filtra grupos, aquí sí entran COUNT, SUM, etc.)
        # 5. SELECT (proyecta columnas y alias)
        # 6. ORDER BY (ordena el resultado final)
        # 7. LIMIT (recorta)
    sel_nlibros = '''
        SELECT 
            a.nombre, 
            COUNT(l.id) AS libros, 
            COALESCE(SUM(l.disponibles), 0) AS disponibles
        FROM autores a
        LEFT JOIN libros l ON l.autor_id = a.id 
        GROUP BY a.id, a.nombre
        ORDER BY libros DESC, a.nombre ASC
    '''
    # Se ejecuta la consulta SQL
    cur.execute(sel_nlibros)
    # obteniendo las cabeceras con cur.description y recogiendo el valor de la posición 0
    columnas = [cabecera[0] for cabecera in cur.description]
    filas = cur.fetchall()
    print('\nb) Número de libros y ejemplares disponibles por autor:')
    print('-------------------------------------------------')
    print(f"| {columnas[0]:^22} | {columnas[1]} | {columnas[2]} |")
    print('-------------------------------------------------')
    for fila in filas:
        print(f"| {fila[0]:<22} | {fila[1]:>6} | {fila[2]:>11} |")
    print('-------------------------------------------------')

    # c) Autores con más de un libro
    # diferencia entre WHERE y HAVING, es que WHERE filtra antes de agrupar, 
    # mientras que HAVING evalua antes que el SELECT
    # El orden correcto es siempre FROM / JOIN → GROUP BY → HAVING → ORDER BY.
    # INNER JOIN descarta los autores sin libros directamente 
    sel_autores = '''
        SELECT 
            a.nombre, 
            COUNT(l.id) AS libros
        FROM autores a
        INNER JOIN libros l ON l.autor_id = a.id         
        GROUP BY a.id, a.nombre
        HAVING COUNT(l.id) > 1
        ORDER BY libros DESC, a.nombre ASC
    '''
     # Se ejecuta la consulta SQL
    cur.execute(sel_autores)
    # obteniendo las cabeceras con cur.description y recogiendo el valor de la posición 0
    columnas = [cabecera[0] for cabecera in cur.description]
    filas = cur.fetchall()
    print('\nc) Autores con más de un libro:')
    print('-----------------------------------')
    print(f"| {columnas[0]:^22} | {columnas[1]} |")
    print('-----------------------------------')
    for fila in filas:
        print(f"| {fila[0]:<22} | {fila[1]:>6} |")
    print('-----------------------------------')
    
    # d) Préstamos pendientes de devolver: socio, título y fecha.
    # SQL no funciona = NULL (ni != NULL); siempre se usa IS NULL / IS NOT NULL.
    # El orden correcto es siempre FROM / JOIN → WHERE → GROUP BY → HAVING → ORDER BY.
    sel_prestamos = '''
        SELECT 
            s.nombre as socio, 
            l.titulo, 
            p.fecha_prestamo
        FROM prestamos p
        INNER JOIN socios s ON p.socio_id = s.id 
        INNER JOIN libros l ON p.libro_id = l.id
        WHERE p.fecha_devolucion IS NULL
        ORDER BY fecha_prestamo, s.nombre
    '''
    cur.execute(sel_prestamos)
    columnas = [cabecera[0] for cabecera in cur.description]
    filas = cur.fetchall()
    print('\nd) Préstamos pendientes de devolver: socio, título y fecha:')
    print('----------------------------------------------------------')
    print(f"| {columnas[0]:^10} | {columnas[1]:^24} | {columnas[2]:^14} |")
    print('----------------------------------------------------------')
    for fila in filas:
        print(f"| {fila[0]:<10} | {fila[1]:<24} | {fila[2]:>14} |")
    print('----------------------------------------------------------')

    # e) Libros que nunca se han presta.
    # SQL no funciona = NULL (ni != NULL); siempre se usa IS NULL / IS NOT NULL.
    # El orden correcto es siempre FROM / JOIN → WHERE → GROUP BY → HAVING → ORDER BY.
    # sel_libros_no_prestados = '''
    #     SELECT 
    #         l.titulo
    #     FROM libros l
    #     LEFT JOIN prestamos p ON p.libro_id = l.id
    #     WHERE p.libro_id IS NULL
    #     ORDER BY l.id DESC
    # '''
    sel_libros_no_prestados = '''
            SELECT l.titulo
            FROM libros l
            WHERE l.id NOT IN(
                SELECT libro_id
                FROM prestamos p
                WHERE p.libro_id IS NOT NULL
            )
            ORDER BY l.titulo
        '''
    cur.execute(sel_libros_no_prestados)
    columnas = [cabecera[0] for cabecera in cur.description]
    filas = cur.fetchall()
    print('\ne) Libros que nunca se han presta:')
    print('--------------------------------------')
    print(f"| {columnas[0]:^34} |")
    print('--------------------------------------')
    for fila in filas:
        print(f"| {fila[0]:<34} |")
    print('--------------------------------------')

    # f) Libros de autores de un país (consulta parametrizada)
    sel_nacionalidad_libro = '''
        SELECT l.titulo
        FROM libros l
        WHERE EXISTS(
            SELECT 1
            FROM autores a
            WHERE a.id = l.autor_id 
            AND a.nacionalidad = ?
        )
    '''
    print('\nf) Libros de autores de un país:')
    nacionalidad = input("Indica la nacionalidad de un autor: ").strip().title()
    cur.execute(sel_nacionalidad_libro, (nacionalidad,))
    columnas = [cabecera[0] for cabecera in cur.description]
    filas = cur.fetchall()
    print('--------------------------------------')
    # print(f"| {columnas[0]:^34} |")
    # print('--------------------------------------')
    for fila in filas:
        print(f"| {fila[0]:<34} |")
    print('--------------------------------------')

    print(f"\ng) Restricciones en acción:")
    print('-------------------------------------------------------------------------------------')
    probar_integridad(con)
    print('-------------------------------------------------------------------------------------')

    




