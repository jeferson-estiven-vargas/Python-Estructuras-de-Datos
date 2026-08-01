# Modulo 4 - RETO: Tiendas y recomendaciones de películas
# Objetivo: combinar el análisis de catálogos de tres tiendas usando métodos de set,
# y recomendaciones de películas usando los operadores matemáticos de conjuntos.

# ============================================================
# PARTE 1: catálogos de las tres tiendas
# ============================================================

# Definir tienda_centro, tienda_norte y tienda_sur como sets de productos
tienda_centro = {"Laptop", "Mouse", "Teclado", "Monitor", "Audífonos"}
tienda_norte = {"Mouse", "Teclado", "Webcam", "Micrófono", "Monitor"}
tienda_sur = {"Laptop", "Tablet", "Mouse", "Impresora", "Micrófono"}

# Calcular catalogo_completo con union()
catalogo_completo = tienda_centro.union(tienda_norte, tienda_sur)
print("--- Catálogo completo (unión de las 3 tiendas) ---")
print(catalogo_completo)

# Calcular productos_comunes con intersection()
productos_comunes = tienda_centro.intersection(tienda_norte, tienda_sur)
print("\nProductos que las 3 tiendas tienen en común:")
print(productos_comunes)

# Exclusivos de cada tienda con difference(union())
exclusivos_centro = tienda_centro.difference(tienda_norte.union(tienda_sur))
exclusivos_norte = tienda_norte.difference(tienda_centro.union(tienda_sur))
exclusivos_sur = tienda_sur.difference(tienda_centro.union(tienda_norte))

print("\n--- Productos exclusivos de cada tienda ---")
print("Solo en Centro:", exclusivos_centro)
print("Solo en Norte:", exclusivos_norte)
print("Solo en Sur:", exclusivos_sur)

# Verificar pares con isdisjoint()
print("\n--- ¿Hay tiendas sin ningún producto en común (solapamiento)? ---")
print("Centro y Norte son disjuntas:", tienda_centro.isdisjoint(tienda_norte))
print("Centro y Sur son disjuntas:", tienda_centro.isdisjoint(tienda_sur))
print("Norte y Sur son disjuntas:", tienda_norte.isdisjoint(tienda_sur))


# ============================================================
# PARTE 2: recomendaciones de películas según géneros
# ============================================================

# Definir usuario1, usuario2, usuario3 como sets de géneros cinematográficos
usuario1 = {"Acción", "Aventura", "Ciencia Ficción", "Drama"}
usuario2 = {"Comedia", "Drama", "Romance", "Ciencia Ficción"}
usuario3 = {"Terror", "Suspenso", "Acción", "Drama"}

# Calcular con & | - ^ para comunes, universo, exclusivos y diferencias
generos_en_comun = usuario1 & usuario2 & usuario3          # (&) a los 3 usuarios les gusta
universo_de_generos = usuario1 | usuario2 | usuario3       # (|) todos los géneros combinados
exclusivos_usuario1 = usuario1 - (usuario2 | usuario3)      # (-) solo le gustan al usuario1
diferencia_usuario1_usuario2 = usuario1 ^ usuario2          # (^) le gusta a uno de los dos, no a ambos

print("\n--- Análisis de géneros favoritos ---")
print("Género(s) en común entre los 3 usuarios:", generos_en_comun)
print("Universo de géneros (todos combinados):", universo_de_generos)
print("Géneros exclusivos del usuario1:", exclusivos_usuario1)
print("Diferencia simétrica usuario1 vs usuario2:", diferencia_usuario1_usuario2)

# Usar <= para verificar subconjunto
es_subconjunto = generos_en_comun <= usuario1
print("¿Los géneros en común son subconjunto de usuario1?:", es_subconjunto)

# ============================================================
# Resumen final integrado
# ============================================================
print("\n=== RESUMEN FINAL ===")
print(f"El catálogo completo tiene {len(catalogo_completo)} productos distintos.")
print(f"Las 3 tiendas comparten {len(productos_comunes)} producto(s): {productos_comunes}")
print(f"Entre los 3 usuarios, el universo de géneros tiene {len(universo_de_generos)} géneros distintos.")
print(f"A los 3 usuarios les gusta en común: {generos_en_comun if generos_en_comun else 'ningún género en común'}")
