# Informe del equipo: campamento

Integrantes: 

## 1. El mundo

Qué es un estado, qué es una decisión y qué reglas tiene el mundo.

## 2. El árbol a mano

![Árbol del nivel 1](arbol_nivel1.jpg)

Nodos sin contar la raíz: . Pasos de la generación 2 en el nivel 1: .

## 3. Las reglas

**Regla 1.** Si al aplicar la decisión una carpa queda en la misma casilla que otra, la toca (ortogonal o diagonalmente) o hace que una fila o columna supere su cupo, entonces esa decisión no lleva a ninguna solución.

Por qué es verdadera: las reglas del campamento exigen que ninguna carpa toque a otra (ni siquiera en diagonal) y que el total de carpas por fila y por columna sea exactamente igual al cupo indicado. Como las carpas ya puestas no se mueven ni se quitan, una violación inmediata de adyacencia o exceso de cupo nunca puede corregirse en pasos posteriores.

En el nivel 3 hace 156 podas y evita 0 pasos y 156 tropiezos de la generación 2.

**Regla 2.** Si al aplicar la decisión alguna fila o columna queda con menos casillas libres válidas (sin árbol, sin carpa y sin tocar carpas ya ubicadas) que las carpas que aún le faltan para completar su cupo, entonces esa decisión no lleva a ninguna solución.

Por qué es verdadera: cada carpa que falta por colocar en una fila o columna necesita ocupar una casilla libre que no toque a ninguna carpa existente. Si la cantidad de casillas disponibles que cumplen esa condición ya es estrictamente menor que el déficit de carpas de esa fila o columna, es imposible completar el cupo sin violar las reglas.

En el nivel 3 hace 122 podas y evita 13 pasos y 156 tropiezos de la generación 2. Juntas (Regla 1 y Regla 2) hacen 122 podas y evitan 13 pasos y 156 tropiezos. 

## 4. La tabla

```text
nivel  generacion                   soluciones    pasos  tropiezos   deduce   poda

1      Generación 1 · a ciegas               1      195        143        0      0

1      Generación 2 · con hilo               1       11         28        0      0

1      Generación 3 · cupos y espacios          1        8          0        0     20

2      Generación 1 · a ciegas               1     2496       1727        0      0

2      Generación 2 · con hilo               1       21         55        0      0

2      Generación 3 · cupos y espacios          1       16          0        0     42

3      Generación 1 · a ciegas               1    27795      20735        0      0

3      Generación 2 · con hilo               1       60        156        0      0

3      Generación 3 · cupos y espacios          1       47          0        0    122

4      Generación 1 · a ciegas               1   270012     186623        0      0

4      Generación 2 · con hilo               1      205        538        0      0

4      Generación 3 · cupos y espacios          1      117          0        0    303
```

Los números muestran que las tres generaciones encuentran exactamente la misma solución (1) en todos los niveles, lo que confirma que ninguna regla descarta respuestas válidas. Además, la Generación 3 reduce los tropiezos a 0 en los cuatro niveles y disminuye la cantidad de pasos respecto a la Generación 2 (por ejemplo, en el nivel 3 baja de 60 pasos y 156 tropiezos a 47 pasos y 0 tropiezos con 122 podas, y en el nivel 4 pasa de 205 pasos a 117 pasos).

## 5. Lo que salió mal

Un error real del equipo, cómo lo detectaron y cómo lo corrigieron.
