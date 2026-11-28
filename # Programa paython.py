# Programa para calcular el reabastecimiento de inventario
 
# Matriz de inventario
# [Codigo, Nombre, Stock actual, Stock minimo requerido]
 
inventario = [
    [101, "Cuadernos", 8, 20],
    [102, "Lapices", 30, 15],
    [103, "Borradores", 4, 12],
    [104, "Reglas", 10, 10],
    [105, "Marcadores", 6, 18]
]
 
# Funcion para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
 
    return cantidad_pedir
 
# Mostrar informe de reabastecimiento
print("INFORME DE REABASTECIMIENTO")
print("--------------------------------")
 
# Recorrer la matriz de inventario
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
 
    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )
 
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)
    print("--------------------------------")
 