import time        # biblioteca para medir tiempo de ejecución
import random      # biblioteca para generar números aleatorios
import sys         # biblioteca para configurar parámetros del sistema
sys.setrecursionlimit(20000)  # aumenta el límite de recursión de 1000 a 20000 llamadas


# Algoritmos de búsqueda lineal

# 1. Enfoque iterativo
def busqueda_secuencial_iterativo(lista, objetivo):
    # recorre la lista posición por posición
    for i in range(len(lista)):
        # si el elemento en la posición i es igual al objetivo
        if lista[i] == objetivo:
            return i    # retorna el índice donde se encontró
    return -1           # si no lo encontró en toda la lista, retorna -1

print(busqueda_secuencial_iterativo(['hola', 3, True, -45.78, 8, 9], 9))  # prueba

# 2. Enfoque recursivo
def busqueda_secuencial_recursivo(lista, objetivo, i=0):
    # caso base 1: llegamos al final sin encontrar el objetivo
    if i >= len(lista):
        return -1
    # caso base 2: encontramos el objetivo en la posición i
    if lista[i] == objetivo:
        return i
    # llamada recursiva: busca en el resto de la lista avanzando una posición
    return busqueda_secuencial_recursivo(lista, objetivo, i + 1)

print(busqueda_secuencial_recursivo(['hola', 3, True, -45.78, 8, 9], 3))  # prueba

# Análisis de tiempo computacional

sizes = [10, 100, 1000, 10000]  # tamaños de lista a probar

for size in sizes:
    lista_ordenada    = list(range(size))              # lista ordenada
    lista_desordenada = random.sample(range(size), size)  # lista con elementos en orden aleatorio
    objetivo          = random.randint(0, size - 1)    # elemento a buscar, elegido al azar

    # prueba iterativa con lista ordenada
    inicio = time.perf_counter()                       # captura el tiempo antes de ejecutar
    busqueda_secuencial_iterativo(lista_ordenada, objetivo)
    fin = time.perf_counter()                          # captura el tiempo después de ejecutar
    print(f"Iterativa | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")  # muestra el tiempo en microsegundos

    # prueba iterativa con lista desordenada
    inicio = time.perf_counter()
    busqueda_secuencial_iterativo(lista_desordenada, objetivo)
    fin = time.perf_counter()
    print(f"Iterativa | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista ordenada
    inicio = time.perf_counter()
    busqueda_secuencial_recursivo(lista_ordenada, objetivo)
    fin = time.perf_counter()
    print(f"Recursiva | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista desordenada
    inicio = time.perf_counter()
    busqueda_secuencial_recursivo(lista_desordenada, objetivo)
    fin = time.perf_counter()
    print(f"Recursiva | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    print()  # línea en blanco para separar los resultados de cada tamaño



#Documentación de las entradas, salidas y restricciones de cada funcion

# 1. busqueda_secuencial_iterativo(lista, objetivo)
#   Entradas:
#       lista (list)  : lista de elementos, puede estar ordenada o desordenada.
#       objetivo      : elemento a buscar, puede ser de cualquier tipo.
#   Salidas:
#       int: índice donde se encontró el objetivo, o -1 si no está en la lista.
#   Restricciones:
#       - La lista no debe estar vacía.
#       - El objetivo debe ser comparable con los elementos de la lista.

# 2. busqueda_secuencial_recursivo(lista, objetivo, i=0)
#   Entradas:
#       lista (list)  : lista de elementos, puede estar ordenada o desordenada.
#       objetivo      : elemento a buscar, puede ser de cualquier tipo.
#       i (int)       : índice actual de búsqueda, por defecto 0.
#   Salidas:
#       int: índice donde se encontró el objetivo, o -1 si no está en la lista.
#   Restricciones:
#       - La lista no debe estar vacía.
#       - El objetivo debe ser comparable con los elementos de la lista.
#       - Con listas muy grandes puede alcanzar el límite de recursión de Python.