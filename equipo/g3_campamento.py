# g3_campamento.py  ---  generacion 3 del equipo
#
# Regla 1. Si al aplicar la decision se choca/toca otra carpa o se excede
# un cupo de fila o columna, entonces esa decision no lleva a solucion.
# Regla 2. Si al aplicar la decision, en alguna fila o columna ya no quedan
# suficientes casillas libres (no ocupadas ni tocando carpas) para alcanzar
# su cupo, entonces esa decision no lleva a solucion.


# ----------------------------------------------------------------- las reglas
# Cada regla recibe el estado y una decision que TODAVIA NO se ha tomado.
# Devuelve True solo si puede asegurar que esa decision no lleva a ninguna
# solucion. Si no esta segura, devuelve False: en la duda, no se poda.
# La primera linea del docstring es la frase que sale en la pelicula.


def regla_1(mundo, caso, estado, decision):
    """Regla 1: si la decision choca, toca otra carpa o excede un cupo, podar."""
    nuevo = mundo.aplicar(caso, estado, decision)
    return mundo.viola(caso, nuevo) != ""


def _casilla_bloqueada_por_carpas(carpas_coords, f, c):
    for cf, cc in carpas_coords:
        if abs(cf - f) <= 1 and abs(cc - c) <= 1:
            return True
    return False


def regla_2(mundo, caso, estado, decision):
    """Regla 2: si ya no alcanzan casillas libres para el cupo de una fila o columna, podar."""
    nuevo = mundo.aplicar(caso, estado, decision)
    if mundo.viola(caso, nuevo) != "":
        return True
    carpas = nuevo.get("carpas", {})
    coords = list(carpas.values())
    arboles = set(caso.get("arboles", []))
    n = caso.get("n", 0)

    for f in range(n):
        cupo = caso["cupo_filas"][f]
        actuales = sum(1 for cf, _ in coords if cf == f)
        faltan = cupo - actuales
        if faltan > 0:
            libres_fila = 0
            for c in range(n):
                pos = (f, c)
                if pos not in arboles and not _casilla_bloqueada_por_carpas(coords, f, c):
                    libres_fila += 1
            if libres_fila < faltan:
                return True

    for c in range(n):
        cupo = caso["cupo_columnas"][c]
        actuales = sum(1 for _, cc in coords if cc == c)
        faltan = cupo - actuales
        if faltan > 0:
            libres_col = 0
            for f in range(n):
                pos = (f, c)
                if pos not in arboles and not _casilla_bloqueada_por_carpas(coords, f, c):
                    libres_col += 1
            if libres_col < faltan:
                return True

    return False


REGLAS = [regla_1, regla_2]   # las reglas que usa el agente; para apagar una, quitenla de esta lista


def descartada(mundo, caso, estado, decision):
    """El texto de la primera regla que descarta la decision, o "" si ninguna la descarta."""
    for regla in REGLAS:
        if regla(mundo, caso, estado, decision):
            return regla.__doc__.strip().split("\n")[0]
    return ""


# ----------------------------------------------------------------- la busqueda (la de la generacion 2, con las reglas)
def resolver(mundo, caso, bit):
    """Busca todas las soluciones del caso. Devuelve cuantas hallo."""
    return buscar(mundo, caso, mundo.inicio(caso), bit)


def buscar(mundo, caso, estado, bit):
    if mundo.completo(caso, estado):                       # caso base: todo decidido y nada roto
        bit.registrar("solucion", estado, mundo.respuesta(caso, estado))
        return 1
    total = 0
    for decision in mundo.opciones(caso, estado):
        regla = descartada(mundo, caso, estado, decision)
        if regla != "":                                    # una regla asegura que por ahi no hay solucion
            bit.registrar("podar", estado, regla)
            continue
        nuevo = mundo.aplicar(caso, estado, decision)
        falla = mundo.viola(caso, nuevo)
        if falla == "":
            bit.registrar("avanzar", nuevo, mundo.decir(caso, decision))
            total = total + buscar(mundo, caso, nuevo, bit)
            bit.registrar("retroceder", estado)            # el hilo: volver a donde estaba
        else:
            bit.registrar("rechazar", nuevo, falla)
    return total
