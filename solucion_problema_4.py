# Problema 4 - Videoteca digital
# Cuenta los títulos que cumplen los criterios de actualidad y calificacion.

catalogo = [
    ["Inception", 2010, 9.0, "Ciencia ficcion"],
    ["Soul", 2020, 8.1, "Animacion"],
    ["Dune", 2021, 8.0, "Ciencia ficcion"],
    ["Encanto", 2021, 7.8, "Animacion"],
    ["Spider-Man: No Way Home", 2021, 8.4, "Accion"],
    ["Oppenheimer", 2023, 8.6, "Drama"],
    ["The Batman", 2022, 7.9, "Accion"]
]

CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2020


def contar_titulos(catalogo, calificacion_minima, anio_limite):
    """Retorna la cantidad de titulos que cumplen ambos criterios."""
    contador = 0

    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)

print("REPORTE DE LA VIDEOTECA")
print("-----------------------")
print("Calificacion minima:", CALIFICACION_MINIMA)
print("Anio limite:", ANIO_LIMITE)
print("Total de titulos que cumplen ambos criterios:", total)
