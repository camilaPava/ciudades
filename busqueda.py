def busqueda_binaria(lista, elemento, inicio=0, fin=None):
    if fin is None:
        fin = len(lista) - 1

    if inicio > fin:
        return -1  # No encontrado

    medio = (inicio + fin) // 2

    if lista[medio] == elemento:
        return medio
    elif lista[medio] < elemento:
        return busqueda_binaria(lista, elemento, medio + 1, fin)
    else:
        return busqueda_binaria(lista, elemento, inicio, medio - 1)
