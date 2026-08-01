# Modulo 3 - RETO: Análisis de ventas por región
# Objetivo: analizar un diccionario anidado de ventas trimestrales,
# calculando totales, encontrando máximos y generando un reporte con porcentajes.

# Definir ventas_por_region como dict anidado { region: { Q1, Q2, Q3, Q4 } }
ventas_por_region = {
    "Norte": {"Q1": 15000, "Q2": 18000, "Q3": 16500, "Q4": 21000},
    "Sur": {"Q1": 12000, "Q2": 13500, "Q3": 14000, "Q4": 15500},
    "Este": {"Q1": 20000, "Q2": 19500, "Q3": 22000, "Q4": 24000},
    "Oeste": {"Q1": 9000, "Q2": 9500, "Q3": 10000, "Q4": 11000},
}

# Calcular ventas totales con items() y sum(values())
totales_por_region = {}
for region, trimestres in ventas_por_region.items():
    totales_por_region[region] = sum(trimestres.values())

print("--- Total anual por región ---")
print(totales_por_region)

# Encontrar region con max() key=lambda
region_top = max(totales_por_region.items(), key=lambda item: item[1])
print(f"\nRegión con mayores ventas: {region_top[0]} (total: {region_top[1]})")

# Inicializar totales_por_trimestre
totales_por_trimestre = {"Q1": 0, "Q2": 0, "Q3": 0, "Q4": 0}

# Acumular con iteracion anidada
for region, trimestres in ventas_por_region.items():
    for trimestre, monto in trimestres.items():
        totales_por_trimestre[trimestre] += monto

print("\n--- Total acumulado por trimestre (todas las regiones) ---")
print(totales_por_trimestre)

# Calcular gran_total
gran_total = sum(totales_por_region.values())
print(f"\nGran total anual: {gran_total}")

# Generar porcentajes con dict comprehension
porcentajes_por_region = {
    region: (total / gran_total) * 100
    for region, total in totales_por_region.items()
}

# Imprimir reporte ordenado
print("\n--- Reporte final (de mayor a menor) ---")
for region, total in sorted(totales_por_region.items(), key=lambda item: item[1], reverse=True):
    print(f"{region}: {total} ({porcentajes_por_region[region]:.1f}%)")
