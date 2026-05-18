import time      # biblioteca para medir tiempo de ejecución
import random    # biblioteca para generar números aleatorios
import sys       # biblioteca para configurar parámetros del sistema
sys.setrecursionlimit(20000)  # aumenta el límite de recursión de 1000 a 20000 llamadas


# Algoritmos de ordenamiento por selección

# 1. Versión con enfoque iterativo
def seleccion_iterativa(lista):
    n = len(lista)                          # guarda la longitud de la lista
    for i in range(n):                      # recorre cada posición de la lista
        minimo = i                          # asume que el mínimo está en la posición i
        for j in range(i + 1, n):          # busca el mínimo real en la parte no ordenada
            if lista[j] < lista[minimo]:    # si encuentra un elemento menor
                minimo = j                  # actualiza la posición del mínimo
        lista[i], lista[minimo] = lista[minimo], lista[i]  # coloca el mínimo en su posición correcta
    return lista

# 2. Versión con enfoque recursivo
def seleccion_recursiva(lista, i=0):
    n = len(lista)
    if i >= n - 1:                          # caso base: queda un solo elemento, ya está ordenado
        return lista
    minimo = i                              # asume que el mínimo está en la posición i
    for j in range(i + 1, n):              # busca el mínimo en la parte no ordenada
        if lista[j] < lista[minimo]:        # si encuentra un elemento menor
            minimo = j                      # actualiza la posición del mínimo
    lista[i], lista[minimo] = lista[minimo], lista[i]  # coloca el mínimo en su posición correcta
    return seleccion_recursiva(lista, i + 1)  # llama recursivamente desde la siguiente posición


# Análisis de tiempo computacional

sizes = [10, 100, 1000, 10000]  # tamaños de lista a probar

for size in sizes:
    lista_ordenada    = list(range(size))               # lista ordenada
    lista_desordenada = random.sample(range(size), size)   # lista con elementos en orden aleatorio
    lista_invertida   = list(range(size, 0, -1))        # lista invertida

    # prueba iterativa con lista ordenada
    inicio = time.perf_counter()
    seleccion_iterativa(lista_ordenada.copy())           
    fin = time.perf_counter()
    print(f"Iterativa | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba iterativa con lista desordenada
    inicio = time.perf_counter()
    seleccion_iterativa(lista_desordenada.copy())
    fin = time.perf_counter()
    print(f"Iterativa | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba iterativa con lista invertida
    inicio = time.perf_counter()
    seleccion_iterativa(lista_invertida.copy())
    fin = time.perf_counter()
    print(f"Iterativa | invertida   | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista ordenada
    inicio = time.perf_counter()
    seleccion_recursiva(lista_ordenada.copy())
    fin = time.perf_counter()
    print(f"Recursiva | ordenada    | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista desordenada
    inicio = time.perf_counter()
    seleccion_recursiva(lista_desordenada.copy())
    fin = time.perf_counter()
    print(f"Recursiva | desordenada | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    # prueba recursiva con lista invertida
    inicio = time.perf_counter()
    seleccion_recursiva(lista_invertida.copy())
    fin = time.perf_counter()
    print(f"Recursiva | invertida   | n={size:<6} | {(fin - inicio) * 1_000_000:.4f} µs")

    print()  # línea en blanco para separar los resultados de cada tamaño



#Documentación de las entradas, salidas y restricciones de cada funcion

# seleccion_iterativa(lista)
#   Entradas:
#       lista (list)  : lista de elementos numéricos a ordenar.
#   Salidas:
#       list: la misma lista ordenada de menor a mayor.
#   Restricciones:
#       - Los elementos deben ser comparables entre sí (todos numéricos).

# seleccion_recursiva(lista, i=0)
#   Entradas:
#       lista (list)  : lista de elementos numéricos a ordenar.
#       i (int)       : posición actual desde donde se busca el mínimo, por defecto 0.
#   Salidas:
#       list: la misma lista ordenada de menor a mayor.
#   Restricciones:
#       - Los elementos deben ser comparables entre sí (todos numéricos).
#       - Con listas muy grandes puede alcanzar el límite de recursión de Python.