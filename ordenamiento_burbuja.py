import time      # biblioteca para medir tiempo de ejecución
import random    # biblioteca para generar números aleatorios
import sys       # biblioteca para configurar parámetros del sistema
sys.setrecursionlimit(20000)  # aumenta el límite de recursión de 1000 a 20000 llamadas

# Algoritmos de ordenamiento de burbuja

# 1. Versión con enfoque iterativo
def burbuja_iterativa(lista):
    n = len(lista)                         # guarda la longitud de la lista
    for i in range(n - 1):                 # repite n-1 pasadas sobre la lista
        for j in range(n - i - 1):         # en cada pasada, los últimos i elementos ya están ordenados
            if lista[j] > lista[j + 1]:    # si el elemento actual es mayor que el siguiente
                lista[j], lista[j + 1] = lista[j + 1], lista[j]  # los intercambia
    return lista

# 2. Versión con enfoque recursivo
def burbuja_recursiva(lista, n=None):
    if n is None:
        n = len(lista)          # inicializa n en la primera llamada
    if n <= 1:                  # caso base: lista de un elemento, ya está ordenada
        return lista
    for j in range(n - 1):     # hace una pasada completa, el mayor burbujea al final
        if lista[j] > lista[j + 1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]  # intercambia si están desordenados
    return burbuja_recursiva(lista, n - 1)  # llama recursivamente ignorando el último elemento ya ordenado


# Análisis de tiempo computacional


sizes = [10, 100, 1000, 10000]  # tamaños de lista a probar

for size in sizes:
    lista_ordenada    = list(range(size))              # lista ordenada
    lista_desordenada = random.sample(range(size), size)  # lista con elementos en orden aleatorio
    lista_invertida   = list(range(size, 0, -1))       # lista invertida

    # prueba iterativa con lista ordenada
    inicio = time.perf_counter()
    burbuja_iterativa(lista_ordenada.copy())     
    fin = time.perf_counter()
    print(f"Iterativa | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba iterativa con lista desordenada
    inicio = time.perf_counter()
    burbuja_iterativa(lista_desordenada.copy())
    fin = time.perf_counter()
    print(f"Iterativa | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba iterativa con lista invertida
    inicio = time.perf_counter()
    burbuja_iterativa(lista_invertida.copy())
    fin = time.perf_counter()
    print(f"Iterativa | invertida   | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista ordenada
    inicio = time.perf_counter()
    burbuja_recursiva(lista_ordenada.copy())
    fin = time.perf_counter()
    print(f"Recursiva | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista desordenada
    inicio = time.perf_counter()
    burbuja_recursiva(lista_desordenada.copy())
    fin = time.perf_counter()
    print(f"Recursiva | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista invertida
    inicio = time.perf_counter()
    burbuja_recursiva(lista_invertida.copy())
    fin = time.perf_counter()
    print(f"Recursiva | invertida   | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    print()  # línea en blanco para separar los resultados de cada tamaño




#Documentación de las entradas, salidas y restricciones de cada funcion

# burbuja_iterativa(lista)
#   Entradas:
#       lista (list)  : lista de elementos numéricos a ordenar.
#   Salidas:
#       list: la misma lista ordenada de menor a mayor.
#   Restricciones:
#       - Los elementos deben ser comparables entre sí (todos numéricos).

# burbuja_recursiva(lista, n=None)
#   Entradas:
#       lista (list)  : lista de elementos numéricos a ordenar.
#       n (int)       : tamaño del segmento a ordenar, por defecto la longitud total.
#   Salidas:
#       list: la misma lista ordenada de menor a mayor.
#   Restricciones:
#       - Los elementos deben ser comparables entre sí (todos numéricos).
#       - Con listas muy grandes puede alcanzar el límite de recursión de Python.