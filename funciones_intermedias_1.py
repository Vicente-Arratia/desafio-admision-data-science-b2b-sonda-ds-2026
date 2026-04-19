# 1. Actualizar valores en diccionarios y listas

# Código original
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

# Actualización de valores
matriz[1][0] = 6
cantantes[0]['nombre'] = 'Enrique Martin Morales'
ciudades['México'][2] = 'Monterrey'
coordenadas[0]['latitud'] = 9.9355431

# 2. Iterar a través de una lista de diccionarios

def iterarDiccionario(lista):
    for dic in lista:
        print(f'{list(dic.keys())[0]} - {list(dic.values())[0]}, {list(dic.keys())[1]} - {list(dic.values())[1]}')

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

iterarDiccionario(cantantes)

# 3. Obtener valores de una lista de diccionarios

def iterarDiccionario2(llave, lista):
    for dic in lista:
        print(dic[llave])

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

iterarDiccionario2('nombre', cantantes)
iterarDiccionario2('pais', cantantes)

# 4. Iterar a través de un diccionario con valores de lista

def imprimirInformacion(diccionario):
    for key in diccionario.keys():
        print(f'\n{len(diccionario[key])}', key.upper())
        for val in diccionario[key]:
            print(val)

costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

imprimirInformacion(costa_rica)