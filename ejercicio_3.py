inventario = [
    {"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
    {"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
    {"producto": "Silla", "categoria": "Muebles", "stock": 2},
    {"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]
 
# Crear un diccionario donde la clave sea la categoría y el valor una lista de productos

productos_por_categoria = {}

for item in inventario:
    categoria = item["categoria"]
    producto = item["producto"]
    
    if categoria not in productos_por_categoria:
        productos_por_categoria[categoria] = []
    
    productos_por_categoria[categoria].append(producto)

print(productos_por_categoria)


# Obtener un conjunto de productos agotados.

productos_agotados = set()

for item in inventario:
    if item["stock"] == 0:
        productos_agotados.add(item["producto"])

print(productos_agotados)


# Generar una tupla con los productos cuyo stock sea menor a 5 

productos_stock_bajo = []

for item in inventario:
    if item["stock"] < 5:
        productos_stock_bajo.append(item["producto"])

productos_stock_bajo = tuple(productos_stock_bajo)
print(productos_stock_bajo)


# Calcular el total de productos por categoría 

total_por_categoria = {}

for item in inventario:
    categoria = item["categoria"]
    
    if categoria in total_por_categoria:
        total_por_categoria[categoria] += 1
    else:
        total_por_categoria[categoria] = 1

print(total_por_categoria)

