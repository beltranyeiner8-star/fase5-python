# ---------------------------------------
# FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
# PROBLEMA 3 - AUDITORÍA DE INVENTARIO
# ---------------------------------------

# MATRIZ DEL INVENTARIO
inventario = [
    ["A101", "Arroz", 5, 10],
    ["A102", "Azúcar", 15, 10],
    ["A103", "Aceite", 3, 8],
    ["A104", "Sal", 12, 12],
    ["A105", "Café", 2, 6]
]

# FUNCIÓN PARA CALCULAR LA CANTIDAD A PEDIR
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


# TÍTULO
print("===================================")
print("     LISTA DE PEDIDOS")
print("===================================\n")


# RECORRER LA MATRIZ
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # LLAMAR LA FUNCIÓN
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # MOSTRAR RESULTADOS
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)

    print("-----------------------------------")