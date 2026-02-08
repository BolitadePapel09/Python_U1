ventas = [
    ("Ana", "Enero", "Laptop", 2, 15000),
    ("Luis", "Enero", "Mouse", 10, 250),
    ("Ana", "Febrero", "Laptop", 1, 15000),
    ("Luis", "Febrero", "Teclado", 5, 800),
    ("Ana", "Enero", "Mouse", 3, 250)
]
ingresos_por_empleado = {}

for empleado, mes, producto, cantidad, precio in ventas:
    total = cantidad * precio
    if empleado in ingresos_por_empleado:
        ingresos_por_empleado[empleado] += total
    else:
        ingresos_por_empleado[empleado] = total

print(ingresos_por_empleado)
productos_unicos = set()

for venta in ventas:
    productos_unicos.add(venta[2])

print(productos_unicos)

ingresos_por_mes = {}

for empleado, mes, producto, cantidad, precio in ventas:
    total = cantidad * precio
    if mes in ingresos_por_mes:
        ingresos_por_mes[mes] += total
    else:
        ingresos_por_mes[mes] = total

print(ingresos_por_mes)

empleado_mayor_ingreso = max(
    ingresos_por_empleado,
    key=ingresos_por_empleado.get
)

print("Empleado con mayores ingresos:", empleado_mayor_ingreso)
