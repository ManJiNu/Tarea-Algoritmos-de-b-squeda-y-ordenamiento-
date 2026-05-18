import time      # biblioteca para medir tiempo de ejecución
import random    # biblioteca para generar números aleatorios
import sys       # biblioteca para configurar parámetros del sistema
sys.setrecursionlimit(20000)  # aumenta el límite de recursión de 1000 a 20000 llamadas


# Algoritmos de ordenamiento de rápida (quicksort)


# 1. Versión con enfoque iterativo
def rapida_iterativa(lista):
    if len(lista) <= 1:             # caso base: lista vacía o de un elemento, ya está ordenada
        return lista
    pivote = lista[len(lista) // 2]             # elige el elemento del medio como pivote
    izquierda = [x for x in lista if x < pivote]   # elementos menores al pivote
    medio     = [x for x in lista if x == pivote]  # elementos iguales al pivote
    derecha   = [x for x in lista if x > pivote]   # elementos mayores al pivote
    return rapida_iterativa(izquierda) + medio + rapida_iterativa(derecha)  # une las tres partes ordenadas

# 2. Versión con enfoque recursivo
def rapida_recursiva(lista, low=0, high=None):
    if high is None:
        high = len(lista) - 1       # inicializa high en la primera llamada

    if low < high:                  # mientras haya más de un elemento en el rango
        pivote = lista[high]        # elige el último elemento como pivote
        i = low - 1                 # i apunta al último elemento menor que el pivote

        for j in range(low, high):          # recorre todos los elementos excepto el pivote
            if lista[j] <= pivote:          # si el elemento es menor o igual al pivote
                i += 1                      # avanza el puntero i
                lista[i], lista[j] = lista[j], lista[i]  # mueve el elemento a la zona izquierda

        lista[i + 1], lista[high] = lista[high], lista[i + 1]  # coloca el pivote en su posición correcta
        pi = i + 1                  # pi es la posición final del pivote

        rapida_recursiva(lista, low, pi - 1)    # ordena la mitad izquierda del pivote
        rapida_recursiva(lista, pi + 1, high)   # ordena la mitad derecha del pivote
    return lista


# Análisis de tiempo computacional


sizes = [10, 100, 1000, 10000]  # tamaños de lista a probar

for size in sizes:
    lista_ordenada    = list(range(size))                # lista ordenada
    lista_desordenada = random.sample(range(size), size) # lista con elementos en orden aleatorio
    lista_invertida   = list(range(size, 0, -1))         # lista invertida

    # prueba iterativa con lista ordenada
    inicio = time.perf_counter()
    rapida_iterativa(lista_ordenada.copy())              
    fin = time.perf_counter()
    print(f"Iterativa | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba iterativa con lista desordenada
    inicio = time.perf_counter()
    rapida_iterativa(lista_desordenada.copy())
    fin = time.perf_counter()
    print(f"Iterativa | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba iterativa con lista invertida
    inicio = time.perf_counter()
    rapida_iterativa(lista_invertida.copy())
    fin = time.perf_counter()
    print(f"Iterativa | invertida   | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista ordenada
    inicio = time.perf_counter()
    rapida_recursiva(lista_ordenada.copy())
    fin = time.perf_counter()
    print(f"Recursiva | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista desordenada
    inicio = time.perf_counter()
    rapida_recursiva(lista_desordenada.copy())
    fin = time.perf_counter()
    print(f"Recursiva | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista invertida
    inicio = time.perf_counter()
    rapida_recursiva(lista_invertida.copy())
    fin = time.perf_counter()
    print(f"Recursiva | invertida   | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    print()  # línea en blanco para separar los resultados de cada tamaño



#Documentación de las entradas, salidas y restricciones de cada funcion

# rapida_iterativa(lista)
#   Entradas:
#       lista (list)  : lista de elementos numéricos a ordenar.
#   Salidas:
#       list: una nueva lista ordenada de menor a mayor.
#   Restricciones:
#       - Los elementos deben ser comparables entre sí (todos numéricos).

# rapida_recursiva(lista, low=0, high=None)
#   Entradas:
#       lista (list)  : lista de elementos numéricos a ordenar.
#       low (int)     : índice inferior del rango a ordenar, por defecto 0.
#       high (int)    : índice superior del rango a ordenar, por defecto el último índice.
#   Salidas:
#       list: la misma lista ordenada de menor a mayor.
#   Restricciones:
#       - Los elementos deben ser comparables entre sí (todos numéricos).
#       - Con listas muy grandes puede alcanzar el límite de recursión de Python.