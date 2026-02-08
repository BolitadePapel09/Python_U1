partidas = [
    ("Alex", "Bosque", 120),
    ("Luis", "Desierto", 90),
    ("Alex", "Bosque", 150),
    ("Ana", "Ciudad", 200),
    ("Luis", "Bosque", 110)
]


#
puntos_por_jugador = {}

for jugador, mapa, puntos in partidas:
    if jugador in puntos_por_jugador:
        puntos_por_jugador[jugador] += puntos
    else:
        puntos_por_jugador[jugador] = puntos

print(puntos_por_jugador)


#

mapas_jugados = set()

for jugador, mapa, puntos in partidas:
    mapas_jugados.add(mapa)

print(mapas_jugados)


#

total_puntos = {}
contador_partidas = {}

for jugador, mapa, puntos in partidas:
    if jugador in total_puntos:
        total_puntos[jugador] += puntos
        contador_partidas[jugador] += 1
    else:
        total_puntos[jugador] = puntos
        contador_partidas[jugador] = 1

promedio_puntos = {}

for jugador in total_puntos:
    promedio_puntos[jugador] = total_puntos[jugador] / contador_partidas[jugador]

print(promedio_puntos)


#

puntos_por_mapa = {}

for jugador, mapa, puntos in partidas:
    if mapa in puntos_por_mapa:
        puntos_por_mapa[mapa] += puntos
    else:
        puntos_por_mapa[mapa] = puntos

mapa_mas_puntos = max(
    puntos_por_mapa,
    key=puntos_por_mapa.get
)

print("Mapa con más puntos:", mapa_mas_puntos)


#