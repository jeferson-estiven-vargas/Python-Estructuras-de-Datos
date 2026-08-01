# Modulo 2 - RETO: Sistema de películas
# Objetivo: construir un catálogo de películas usando tuplas inmutables,
# desempaquetado y técnicas de acceso vistas en el módulo.

# Definir catalogo como tupla de subtuplas (titulo, director, año, puntuacion)
catalogo = (
    ("Inception", "Christopher Nolan", 2010, 8.8),
    ("Interstellar", "Christopher Nolan", 2014, 8.6),
    ("Parasite", "Bong Joon-ho", 2019, 8.5),
    ("El Padrino", "Francis Ford Coppola", 1972, 9.2),
    ("Coco", "Lee Unkrich", 2017, 8.4),
)

# Recorrer catalogo con for desempaquetando los cuatro campos
print("--- Catálogo completo ---")
for titulo, director, año, puntuacion in catalogo:
    print(f"{titulo} ({año}) - Dir: {director} - Puntuación: {puntuacion}")

# Usar operador * para separar la primera película del resto
primera, *resto = catalogo
print("\nPrimera película:", primera)
print("Resto de películas:", resto)


# Definir buscar_por_director(director)
def buscar_por_director(director):
    # devuelve una tupla (usando una generator expression + tuple()) con las coincidencias
    coincidencias = tuple(pelicula for pelicula in catalogo if pelicula[1] == director)
    return coincidencias


# Definir obtener_estadisticas(peliculas)
def obtener_estadisticas(peliculas):
    puntuaciones = [pelicula[3] for pelicula in peliculas]
    minima = min(puntuaciones)
    maxima = max(puntuaciones)
    promedio = sum(puntuaciones) / len(puntuaciones)
    return minima, maxima, promedio


# Llamar a buscar_por_director e imprimir coincidencias
print("\n--- Películas de Christopher Nolan ---")
peliculas_de_nolan = buscar_por_director("Christopher Nolan")
print(peliculas_de_nolan)

# Desempaquetar retorno de obtener_estadisticas
minima, maxima, promedio = obtener_estadisticas(catalogo)

# Imprimir minima, maxima y promedio
print("\n--- Estadísticas del catálogo ---")
print(f"Puntuación mínima: {minima}")
print(f"Puntuación máxima: {maxima}")
print(f"Puntuación promedio: {promedio:.2f}")
