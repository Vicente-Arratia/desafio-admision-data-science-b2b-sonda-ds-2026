'''
Básico: imprime todos los números enteros del 0 al 100.
'''
for i in range(101):
    print(i)

'''
Múltiples de 2: imprime todos los números múltiplos de 2 entre 2 y 500
'''
for i in range(2, 501, 2):
    print(i)

'''
Contando Vanilla Ice: imprime los números enteros del 1 al 100.
Si es divisible por 5 imprime “ice ice” en vez del número.
Si es divisible por 10, imprime “baby”
'''
for i in range(1, 101):
    if i%10 == 0:
        print("baby")
    elif i%5 == 0:
        print("ice ice")
    else:
        print(i)

'''
Wow. Número gigante a la vista: suma los números pares del 0 al 500,000 e imprime la suma total. (Sorpresa, será un número gigante).
'''
even = []
for i in range(2, 500001, 2):
    even.append(i)
print(sum(even))

'''
Regrésame al 3: imprime los números positivos comenzando desde 2024, en cuenta regresiva de 3 en 3.
'''
for i in range(2024, 0, -3):
    print(i)

'''
Contador dinámico: establece tres variables: numInicial, numFinal y multiplo.
Comenzando en numInicial y pasando por numFinal, imprime los números enteros que sean múltiplos de multiplo.
Por ejemplo: si numInicial = 3, numFinal = 10, y multiplo = 2, el bucle debería de imprimir 4, 6, 8, 10 (en líneas sucesivas).
'''
numInicial = int(input('Ingrese el número inicial: '))
numFinal = int(input('Ingrese el número final: '))

multiplo = 0
while multiplo == 0:
    multiplo = int(input('Ingrese el múltiplo: '))
    if multiplo == 0:
        print('El múltiplo no puede ser 0. Por favor, ingrese un número diferente a 0.')

for num in range(numInicial, numFinal+1):
    if num % multiplo == 0:
        print(num)