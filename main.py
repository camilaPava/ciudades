from ubicacion import Ubicacion
from ruta import Ruta
from busqueda import busqueda_binaria

def main():
    print("Calculadora de rutas en Colombia")

    origen_nombre = input(" Ingresa tu punto de partida: ")
    destino_nombre = input(" Ingresa tu destino final: ")

    n = int(input(" ¿Cuántas paradas intermedias deseas agregar? "))
    paradas = []
    for i in range(n):
        p = input(f" Nombre de la parada {i+1}: ")
        paradas.append(Ubicacion(p))

    origen = Ubicacion(origen_nombre)
    destino = Ubicacion(destino_nombre)

    # Crear y calcular ruta
    ruta = Ruta(origen, paradas, destino)
    mejor_ruta, mejor_distancia = ruta.calcular_mejor_ruta()

    # Mostrar detalles finales
    ruta.mostrar_detalle()

    #  BÚSQUEDA BINARIA 
    nombres = sorted([p.nombre for p in paradas])
    buscado = input("\n ¿Quieres buscar una parada en la lista? Ingresa el nombre: ")
    pos = busqueda_binaria(nombres, buscado)
    if pos != -1:
        print(f" La parada '{buscado}' está en la posición {pos} de la lista ordenada.")
    else:
        print(f" La parada '{buscado}' no fue encontrada.")

if __name__ == "__main__":
    main()
