# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 2

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 30000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto.
    Aplica 15 % de descuento si pertenece a la categoría objetivo
    y su precio base es estrictamente mayor al umbral establecido.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


def mostrar_menu_con_promocion(matriz_menu, categoria_objetivo, umbral):
    """
    Recorre la matriz del menú e imprime el nombre, precio base
    y precio final de cada producto.
    """
    print("=== REPORTE DE MENÚ Y PROMOCIONES ===")
    print(f"Promoción: 15 % de descuento en '{categoria_objetivo}' con precio mayor a ${umbral:,.0f}\n")
    print(f"{'Producto':<25} {'Precio Base':>15} {'Precio Final':>15}")
    print("-" * 57)

    for producto in matriz_menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral
        )

        print(f"{nombre:<25} ${precio_base:>14,.0f} ${precio_final:>14,.0f}")


def main():
    # Matriz del menú: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Bandeja Paisa", "Plato fuerte", 38000],
        ["Pasta Carbonara", "Plato fuerte", 28000],
        ["Limonada Natural", "Bebida", 8000],
        ["Cóctel Especial", "Bebida", 35000],
        ["Salmón a la Plancha", "Plato fuerte", 45000],
        ["Tiramisú", "Postre", 16000],
        ["Empanadas x4", "Entrada", 14000],
    ]

    mostrar_menu_con_promocion(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)


if __name__ == "__main__":
    main()
