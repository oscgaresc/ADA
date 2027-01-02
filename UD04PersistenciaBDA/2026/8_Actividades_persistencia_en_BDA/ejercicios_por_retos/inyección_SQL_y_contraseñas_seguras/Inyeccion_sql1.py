'''
inyección SQL consultas parametrizadas hashlib.pbkdf2_hmac sal aleatoria hmac.compare_digest

Se te entrega este sistema de login vulnerable:
- versión vulnerable
def registrar_inseguro(con, login, password, rol='alumno'):
    with con:
        con.execute(f"INSERT INTO usuarios (login, password, rol) "
                    f"VALUES ('{login}', '{password}', '{rol}')")

def login_inseguro(con, login, password):
    sql = (f"SELECT login, rol FROM usuarios "
            f"WHERE login = '{login}' AND password = '{password}'")
    return con.execute(sql).fetchone()

1. Demuestra el ataque: entra como admin sin conocer su contraseña usando el login admin' -- , y
entra con cualquier usuario con la contraseña ' OR '1'='1 . Explica por qué funciona.
2. Escribe registrar(con, login, password, rol) y login(con, login, password) seguros:
    - Todas las sentencias con parámetros ? .
    - La contraseña nunca se guarda en claro: genera una sal aleatoria de 16 bytes (os.urandom) y
    guarda hashlib.pbkdf2_hmac('sha256', password, sal, 200_000) .
    - Compara los hashes con hmac.compare_digest.
3. Comprueba que los ataques anteriores ya no funcionan.

Programa de prueba
print('--- VERSIÓN VULNERABLE')
con = crear_bd()
registrar_inseguro(con, 'admin', 'S3cret0!', 'admin')
registrar_inseguro(con, 'ana', '1234')
print('a)', login_inseguro(con, 'ana', '1234'))
print('b)', login_inseguro(con, 'ana', 'mala'))
print('c)', login_inseguro(con, "admin' --", 'da igual')) # comenta el resto
print('d)', login_inseguro(con, 'x', "' OR '1'='1"))      # condición siempre cierta
print('e) Contraseñas en claro:', con.execute('SELECT login, password FROM usuarios').fetchall())

print('--- VERSIÓN SEGURA')
con = crear_bd()
registrar(con, 'admin', 'S3cret0!', 'admin')
registrar(con, 'ana', '1234')
print('a)', login(con, 'ana', '1234'))
print('b)', login(con, 'ana', 'mala'))
print('c)', login(con, "admin' --", 'da igual'))
print('d)', login(con, 'x', "' OR '1'='1"))
login_, sal, h = con.execute('SELECT login, sal, hash FROM usuarios').fetchone()
print('e) Se guarda:', login_, sal.hex()[:16] + '...', h.hex()[:16] + '...')

Salida esperada

--- VERSIÓN VULNERABLE
a) ('ana', 'alumno')
b) None
c) ('admin', 'admin')
d) ('admin', 'admin')
e) Contraseñas en claro: [('admin', 'S3cret0!'), ('ana', '1234')]

--- VERSIÓN SEGURA
a) ('ana', 'alumno')
b) None
c) None
d) None
e) Se guarda: admin 3e324a67cbb5e8a9... 814367317ca499ce...

✓ PISTA => En SQL, -- inicia un comentario: todo lo que hay detrás se ignora.

Minireto 1: Comprobar la versión vulnerable de la salida esperada y el motivo del resultado
    --- VERSIÓN VULNERABLE
    a) ('ana', 'alumno') => el login normal funciona -> 'ana' entra con '1234'.
    b) None => el login normal funciona -> falla con 'mala'.
    c) ('admin', 'admin') => (admin' --): comenta el resto del WHERE y entra como admin sin contraseña.
    d) ('admin', 'admin') => (' OR '1'='1): hace que la condición sea siempre verdadera y devuelve el primer usuario (admin).
    e) Contraseñas en claro: [('admin', 'S3cret0!'), ('ana', '1234')] => las contraseñas quedan expuestas.
'''

import sqlite3

# 1. Creando base de datos temporal

def crear_bd_temporal()-> sqlite3.Connection:
    return sqlite3.connect(":memory:")

def crear_tablas(con, segura: bool = False):
    # creando tablas with con
    with con:
        if segura: # Se añade 
            con.execute('''
                CREATE TABLE IF NOT EXISTS usuarios(
                    id INTEGER PRIMARY KEY,
                    login TEXT NOT NULL UNIQUE,
                    sal BLOB NOT NULL,
                    hash BLOB NOT NULL,
                    rol TEXT NOT NULL
                )
            ''')
        else:
             con.execute('''
                CREATE TABLE IF NOT EXISTS usuarios(
                    id INTEGER PRIMARY KEY,
                    login TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL,
                    rol TEXT NOT NULL
                )
            ''')
# Creando datos para en la conexión abierta
def registrar_inseguro(con, login, password, rol='alumno'):
    with con:
        con.execute(f"INSERT INTO usuarios (login, password, rol) "
                    f"VALUES ('{login}', '{password}', '{rol}')")
        

def login_inseguro(con, login, password):
    sel_login =(f"SELECT login, rol FROM usuarios "
                f"WHERE login = '{login}' AND password = '{password}'")
    return con.execute(sel_login).fetchone()
        
       
        

if __name__ == '__main__':
    print('--- VERSIÓN VULNERABLE')
    segura = True
    insegura = not segura
    con = crear_bd_temporal()
    crear_tablas(con, insegura)
    registrar_inseguro(con, 'admin', 'S3cret0!', 'admin')
    registrar_inseguro(con, 'ana', '1234')
    print('a)', login_inseguro(con, 'ana', '1234'))
    print('b)', login_inseguro(con, 'ana', 'mala'))
    print('c)', login_inseguro(con, "admin' --", 'da igual')) # comenta el resto
    print('d)', login_inseguro(con, 'x', "' OR '1'='1")) # condición siempre cierta
    print('e) Contraseñas en claro:', con.execute('SELECT login, password FROM usuarios').fetchall())





    