# 1. Matriz del menú: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Bandeja Paisa", "Plato fuerte", 38000],
    ["Ajiaco", "Plato fuerte", 28000],
    ["Churrasco", "Plato fuerte", 42000],
    ["Tabla de Quesos", "Entrada", 35000],
    ["Limonada de Coco", "Bebida", 12000],
    ["Cheesecake", "Postre", 18000]
]

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 30000
DESCUENTO = 0.15


# 2. Módulo (función) para calcular el precio final
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - DESCUENTO)
    return precio_base


# 3. Recorrido de la matriz y salida de resultados
print(f"Promoción: 15% de descuento en '{CATEGORIA_OBJETIVO}' mayores a ${UMBRAL_PRECIO:,.0f}\n")
print(f"{'Producto':<20} | {'Precio Base':>12} | {'Precio Final':>12}")
print("-" * 50)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
    )

    print(f"{nombre:<20} | ${precio_base:>11,.0f} | ${precio_final:>11,.0f}")