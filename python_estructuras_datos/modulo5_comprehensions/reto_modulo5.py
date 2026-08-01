# Modulo 5 - RETO: Analizador de ventas con las 3 comprehensions
# Objetivo: usar list, dict y set comprehension sobre un dataset de ventas
# para calcular totales, generar mapeos, detectar unicidad y filtrar.

# Definir ventas con 6 productos (producto, unidades, precio, categoria)
ventas = [
    {"producto": "Teclado", "unidades": 15, "precio": 45, "categoria": "Periféricos"},
    {"producto": "Mouse", "unidades": 30, "precio": 25, "categoria": "Periféricos"},
    {"producto": "Monitor", "unidades": 8, "precio": 180, "categoria": "Pantallas"},
    {"producto": "Audífonos", "unidades": 20, "precio": 60, "categoria": "Audio"},
    {"producto": "Micrófono", "unidades": 12, "precio": 90, "categoria": "Audio"},
    {"producto": "Cable USB", "unidades": 50, "precio": 15, "categoria": "Accesorios"},
]

# List comp: valor_total = unidades * precio
valores_totales = [venta["unidades"] * venta["precio"] for venta in ventas]
print("--- Valor total por producto (en el mismo orden de la lista) ---")
print(valores_totales)

# List comp con filtro: productos_destacados (valor > 1000)
productos_destacados = [
    venta["producto"] for venta in ventas
    if venta["unidades"] * venta["precio"] > 1000
]
print("\nProductos destacados (valor > 1000):")
print(productos_destacados)

# Dict comp: producto_info -> nombre: {valor, unidades}
producto_info = {
    venta["producto"]: {"valor": venta["unidades"] * venta["precio"], "unidades": venta["unidades"]}
    for venta in ventas
}
print("\n--- Info por producto (dict comprehension) ---")
print(producto_info)

# Dict comp con filtro: ranking_premium (precio > 50), ordenado por valor desc
ranking_premium = {
    venta["producto"]: venta["unidades"] * venta["precio"]
    for venta in sorted(
        (v for v in ventas if v["precio"] > 50),
        key=lambda v: v["unidades"] * v["precio"],
        reverse=True
    )
}
print("\n--- Ranking premium (precio > 50, ordenado de mayor a menor valor) ---")
print(ranking_premium)

# Set comp: categorias_unicas
categorias_unicas = {venta["categoria"] for venta in ventas}
print("\nCategorías únicas:", categorias_unicas)

# Set comp con filtro: productos_baratos (precio <= 50)
productos_baratos = {venta["producto"] for venta in ventas if venta["precio"] <= 50}
print("Productos baratos (precio <= 50):", productos_baratos)

# Combina las tres: resumen_formateado + gran_total con sum()
resumen_formateado = {
    venta["producto"]: f"{venta['unidades']} uds x ${venta['precio']} = ${venta['unidades'] * venta['precio']}"
    for venta in ventas
    if venta["unidades"] * venta["precio"] > 1000
}
gran_total = sum(valores_totales)

print("\n--- Resumen formateado (productos con valor > 1000) ---")
for producto, detalle in resumen_formateado.items():
    print(f"{producto}: {detalle}")

print(f"\nGran total de ventas: ${gran_total}")
