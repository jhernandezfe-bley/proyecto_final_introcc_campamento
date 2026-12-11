# guion.py  ---  lo que dice el narrador de la pelicula
#
# Cada linea es (capitulo, evento, texto). El evento es el numero que muestra la
# pelicula al pausar; el evento 0 es el comienzo del capitulo.

NIVEL = 2
GUION = [
    (1, 0, "Vas a ciegas por el campamento: armas carpas sin revisar nada hasta tropezar."),
    (1, 7, "Ahí chocaron las carpas de Ana y Carmen, pero como no revisas a tiempo seguiste de largo."),
    (2, 0, "Segunda generación. Ahora revisas tras cada paso y retrocedes con el hilo cuando algo falla."),
    (2, 2, "Te pasaste del cupo de la fila 2 en el segundo evento, así que esta vez frenaste al instante."),
    (2, 84, "Encontraste la solución en el evento 84, tras dar 21 pasos y 55 tropiezos."),
    (3, 0, "Tercera generación. Antes de cada decisión revisas choques, cupos y espacios libres para podar."),
    (3, 2, "Poda de primera regla: esa casilla ya choca o supera un cupo, así que ni la intentas."),
    (3, 13, "Poda de segunda regla: ya no alcanzan casillas libres para el cupo, así que cortas esa rama antes de gastar pasos."),
    (3, 61, "Llegaste a la solución en el evento 61 con cero tropiezos y menos pasos que antes."),
]
