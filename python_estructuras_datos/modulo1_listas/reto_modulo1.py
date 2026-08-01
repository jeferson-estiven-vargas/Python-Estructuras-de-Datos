 # Modulo 1 - RETO: Gestión de inventario
# Objetivo: construir un sistema de inventario usando listas anidadas
# que gestione productos, precios y stock.

# Definir inventario con tres productos [nombre, cantidad, precio]
inventario = [
    ["Teclado", 10, 45000],
    ["Mouse", 15, 25000],
    ["Monitor", 5, 480000],
]


# Definir actualizar_precio(producto, nuevo_precio)
def actualizar_precio(producto, nuevo_precio):
    # 'producto' es la sublista misma (ej: inventario[1]), por eso la modificamos directo
    producto[2] = nuevo_precio
    print(f"Precio de '{producto[0]}' actualizado a {producto[2]}")


# Definir registrar_venta(producto, cantidad)
def registrar_venta(producto, cantidad):
    if producto[1] >= cantidad:
        producto[1] -= cantidad
        print(f"Venta registrada: {cantidad} unidad(es) de '{producto[0]}'. Stock restante: {producto[1]}")
    else:
        print(f"Stock insuficiente de '{producto[0]}'. Disponible: {producto[1]}, solicitado: {cantidad}")


# Definir anadir_producto(producto, cantidad, precio)
def anadir_producto(producto, cantidad, precio):
    # aqui 'producto' es el NOMBRE del producto nuevo, se arma la sublista y se agrega al inventario
    inventario.append([producto, cantidad, precio])
    print(f"Producto nuevo añadido: {producto} ({cantidad} unidades a {precio})")


# Definir mostrar_inventario()
def mostrar_inventario():
    print("\n--- Inventario actual ---")
    for nombre, cantidad, precio in inventario:
        print(f"{nombre:<10} | Stock: {cantidad:<5} | Precio: {precio}")


# Llamar a actualizar_precio con el segundo producto
actualizar_precio(inventario[1], 22000)

# Llamar a registrar_venta con el primer producto
registrar_venta(inventario[0], 3)

# Llamar a anadir_producto con un producto nuevo
anadir_producto("Audífonos", 8, 60000)

# Llamar a mostrar_inventario
mostrar_inventario()
