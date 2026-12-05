#Fase 5
# Estudiante: Andres Mauricio Garcia Fajardo
# Grupo: 213011_181
# Programa: Ingeniería multimedia
# Código fuente: autor
# Curso: Fundamentos de programación (213022)
# Fase 5: Evaluación final POA
# Problema 3: Matriz de inventario para artículos que se deban reabastecer

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta a pedir para un artículo según su stock."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_reporte_pedidos(matriz_inventario):
    """Recorre la matriz y muestra el nombre de cada artículo y la cantidad a solicitar."""
    print("=== LISTA DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in matriz_inventario:
        nombre_articulo = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"- {nombre_articulo}: {cantidad_a_pedir} unidades a pedir")


def main():
    # Matriz de 5 artículos
    inventario = [
        ["ART-01", "Teclado inalámbrico", 4, 10],
        ["ART-02", "Mouse óptico", 15, 12],
        ["ART-03", "Monitor 24 pulgadas", 3, 8],
        ["ART-04", "Cable HDMI 3m", 20, 20],
        ["ART-05", "Disco SSD 512GB", 2, 6]
    ]

    mostrar_reporte_pedidos(inventario)


if __name__ == "__main__":
    main()