import time      # biblioteca para medir tiempo de ejecución
import random    # biblioteca para generar números aleatorios
import sys       # biblioteca para configurar parámetros del sistema
sys.setrecursionlimit(20000)  # aumenta el límite de recursión de 1000 a 20000 llamadas

# Algoritmos de búsqueda binaria

# 1. Versión con enfoque iterativo
def busqueda_binaria_iterativa(lista, objetivo):
    low = 0                    # índice del extremo izquierdo del rango de búsqueda
    high = len(lista) - 1      # índice del extremo derecho del rango de búsqueda

    while low <= high:         # mientras el rango de búsqueda no esté vacío
        mid = (low + high) // 2        # calcula el índice del elemento del medio
        if lista[mid] == objetivo:     # si el elemento del medio es el objetivo
            return mid                 # retorna el índice donde se encontró
        if lista[mid] < objetivo:      # si el medio es menor que el objetivo
            low = mid + 1              # descarta la mitad izquierda, busca a la derecha
        if lista[mid] > objetivo:      # si el medio es mayor que el objetivo
            high = mid - 1             # descarta la mitad derecha, busca a la izquierda
    return -1                  # si el rango quedó vacío, el objetivo no está en la lista

# 2. Versión con enfoque recursivo
def busqueda_binaria_recursiva(lista, objetivo, low=0, high=None):
    if high is None:
        high = len(lista) - 1  # inicializa high en la primera llamada

    if low > high:             # caso base: rango vacío, objetivo no encontrado
        return -1

    mid = (low + high) // 2    # calcula el índice del elemento del medio

    if lista[mid] == objetivo:      # caso base: encontramos el objetivo
        return mid
    elif lista[mid] < objetivo:     # el objetivo está en la mitad derecha
        return busqueda_binaria_recursiva(lista, objetivo, mid + 1, high)
    else:                           # el objetivo está en la mitad izquierda
        return busqueda_binaria_recursiva(lista, objetivo, low, mid - 1)
    

# Análisis de tiempo computacional

sizes = [10, 100, 1000, 10000]  # tamaños de lista a probar

for size in sizes:
    lista_ordenada = list(range(size))  # lista ordenada
    objetivo = size - 1                 # busca el último elemento (peor caso garantizado)

    # prueba iterativa
    inicio = time.perf_counter()        # captura el tiempo antes de ejecutar
    busqueda_binaria_iterativa(lista_ordenada, objetivo)
    fin = time.perf_counter()           # captura el tiempo después de ejecutar
    print(f"Iterativa | ordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")  # muestra tiempo en microsegundos

    # prueba recursiva
    inicio = time.perf_counter()
    busqueda_binaria_recursiva(lista_ordenada, objetivo)
    fin = time.perf_counter()
    print(f"Recursiva | ordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    print()  # línea en blanco para separar los resultados de cada tamaño


#Documentación de las entradas, salidas y restricciones de cada funcion

# busqueda_secuencial_iterativo(lista, objetivo)
#   Entradas:
#       lista (list)  : lista de elementos, puede estar ordenada o desordenada.
#       objetivo      : elemento a buscar, puede ser de cualquier tipo.
#   Salidas:
#       int: índice donde se encontró el objetivo, o -1 si no está en la lista.
#   Restricciones:
#       - La lista no debe estar vacía.
#       - El objetivo debe ser comparable con los elementos de la lista.

# busqueda_secuencial_recursivo(lista, objetivo, i=0)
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