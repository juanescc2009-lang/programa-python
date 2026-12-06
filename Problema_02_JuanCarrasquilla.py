"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 2: Gestión de menú de restaurante y cálculo de promoción.
"""


def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float = 0.15,
) -> tuple[float, bool]:
    """
    Calcula el precio final de un producto según categoría y umbral de precio base.
    Aplica el descuento solo si cumple ambas condiciones simultáneamente.
    """
    aplica_promocion = (
        categoria.strip().lower() == categoria_objetivo.strip().lower()
        and precio_base > umbral_precio
    )
    if aplica_promocion:
        precio_final = precio_base * (1 - porcentaje_descuento)
    else:
        precio_final = precio_base
    return round(precio_final, 2), aplica_promocion


def procesar_menu(
    menu: list[list], categoria_objetivo: str, umbral_precio: float
) -> None:
    """
    Recorre la matriz del menú, calcula el precio final de cada ítem
    y muestra el reporte en pantalla.
    """
    print("=" * 72)
    print("REPORTE DE PRECIOS DEL MENÚ - APLICACIÓN DE PROMOCIÓN (15%)")
    print(f"Categoría objetivo: {categoria_objetivo} | Umbral: ${umbral_precio:,.2f}")
    print("=" * 72)

    for producto in menu:
        nombre_producto = producto[0]
        categoria = producto[1]
        precio_base = float(producto[2])

        precio_final, hubo_descuento = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
        )

        estado_promo = "Promo 15% aplicada" if hubo_descuento else "Sin descuento"
        print(
            f"Producto: {nombre_producto:<24} | "
            f"Base: ${precio_base:>9,.2f} | "
            f"Final: ${precio_final:>9,.2f} | "
            f"{estado_promo}"
        )

    print("=" * 72)


def main() -> None:
    # Matriz con al menos 6 productos de diferentes categorías:
    # [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja de la Casa", "Platos fuertes", 32000],
        ["Lomo a la Plancha", "Platos fuertes", 42000],
        ["Arroz con Pollo", "Platos fuertes", 22000],
        ["Jugo Natural de Mango", "Bebidas", 7000],
        ["Ensalada César", "Entradas", 18000],
        ["Flan de Caramelo", "Postres", 11000],
    ]

    categoria_objetivo = "Platos fuertes"
    umbral_precio = 25000.0

    procesar_menu(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()
