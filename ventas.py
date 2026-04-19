# 1. Carga de Datos:
ventas = [ # Lista de diccionarios que representa las ventas realizadas, donde cada diccionario contiene la fecha de la venta, el producto vendido, la cantidad vendida y el precio por unidad.
    {'fecha': '2024-01-01','producto': 'Producto 1', 'cantidad': 14, 'precio': 100.},
    {'fecha': '2024-01-01','producto': 'Producto 5', 'cantidad': 1, 'precio': 500.},
    {'fecha': '2024-01-02','producto': 'Producto 2', 'cantidad': 30, 'precio': 200.},
    {'fecha': '2024-01-03','producto': 'Producto 3', 'cantidad': 8, 'precio': 150.},
    {'fecha': '2024-01-04','producto': 'Producto 1', 'cantidad': 12, 'precio': 80.}
]

# 2. Cálculo de Ingresos Totales:
total_ventas = [] # Inicializa una lista vacía para almacenar los ingresos generados por cada venta.
for venta in ventas: # Itera sobre cada venta en la lista de ventas para calcular el ingreso generado por cada una.
    total_venta = venta['precio']*venta['cantidad'] # Calcula el ingreso generado por cada venta multiplicando el precio por la cantidad vendida.
    total_ventas.append(total_venta) # Agrega el ingreso de cada venta a la lista total_ventas para su posterior suma.
total = sum(total_ventas) #  Calcula los ingresos totales generados por todas las ventas.

# 3. Análisis del Producto Más Vendido:
ventas_por_producto = {} # Inicializa un diccionario para almacenar la cantidad total vendida por producto.
for venta in ventas: # Itera sobre cada venta en la lista de ventas.
    if venta['producto'] in ventas_por_producto: # Verifica si el producto ya existe en el diccionario.
        ventas_por_producto[venta['producto']] += venta['cantidad'] # Incrementa la cantidad vendida para el producto.
    else: # Si el producto no existe en el diccionario, se inicializa con la cantidad vendida en esa venta.
        ventas_por_producto[venta['producto']] = venta['cantidad'] # Inicializa la cantidad vendida para el producto.

max_producto = max(ventas_por_producto, key = ventas_por_producto.get) # Identifica el producto que tuvo la mayor cantidad total vendida.

# 4. Promedio de Precio por Producto:
precios_por_producto = {} # Inicializa un diccionario para almacenar el total de ingresos y la cantidad total vendida por producto, donde cada clave es el nombre del producto y el valor es una lista que contiene el total de ingresos y la cantidad total vendida.
for venta in ventas: # Itera sobre cada venta en la lista de ventas para calcular el total de ingresos y la cantidad total vendida por producto.
    if venta['producto'] in precios_por_producto: # Verifica si el producto ya existe en el diccionario.
        precios_por_producto[venta['producto']][0] += venta['precio']*venta['cantidad'] # Suma el total de ingresos por producto
        precios_por_producto[venta['producto']][1] += venta['cantidad'] # Suma la cantidad total vendida por producto
    else: # Si el producto no existe en el diccionario, se inicializa con el ingreso generado por la venta actual y la cantidad vendida en esa venta.
        precios_por_producto[venta['producto']] = [venta['precio']*venta['cantidad'], venta['cantidad']] # Inicializa el total de ingresos y cantidad para el producto  

for key, val in precios_por_producto.items(): # Itera sobre cada producto y su correspondiente lista de ingresos y cantidad para convertir las listas a tuplas, lo que hace que los valores sean inmutables.
    precios_por_producto[key] = tuple(val) # Convierte las listas a tuplas para que sean inmutables

promedio_precios = {key: val1/val2 for key, (val1, val2) in precios_por_producto.items()} # Calcula el precio promedio por producto dividiendo el total de ingresos por la cantidad total vendida.

# 5. Ventas por Día:
ingresos_por_dia = {} # Inicializa un diccionario para almacenar los ingresos totales por día, donde cada clave es una fecha y el valor es el ingreso total generado en esa fecha.
for venta in ventas: # Itera sobre cada venta en la lista de ventas.
    if venta['fecha'] in ingresos_por_dia: # Verifica si la fecha ya existe en el diccionario.
        ingresos_por_dia[venta['fecha']] += venta['precio']*venta['cantidad'] # Suma los ingresos por día si la fecha ya existe en el diccionario
    else: # Si la fecha no existe en el diccionario, se inicializa con los ingresos de la venta actual.
        ingresos_por_dia[venta['fecha']] =  venta['precio']*venta['cantidad'] # Inicializa los ingresos para la fecha si no existe en el diccionario

# Representación de Datos:
resumen_ventas = {} # Inicializa un diccionario para almacenar un resumen de las ventas por producto, donde cada clave es el nombre del producto y el valor es otro diccionario que contiene la cantidad total vendida, los ingresos totales y el precio promedio por producto.
for prod in ventas_por_producto.keys(): # Itera sobre cada producto en el diccionario de ventas por producto para construir el resumen de ventas utilizando los datos calculados previamente.
    resumen_ventas[prod] = {
        'cantidad total': precios_por_producto[prod][1],
        'ingresos totales': precios_por_producto[prod][0],
        'precio promedio': promedio_precios[prod]
        }

# Entrega:
print(f"\nLista de ventas original: {ventas}\n")
print(f"Ingresos totales generados: {total}\n")
print(f"Producto más vendido: {max_producto}\n")
print(f"Cantidad total vendida del producto más vendido: {ventas_por_producto[max_producto]} unidades\n")
print(f"Promedio de venta por producto: {promedio_precios}\n")
print(f"Ingresos totales por día: {ingresos_por_dia}\n")
print(f"Resumen de ventas: {resumen_ventas}")