from distancia import Distancia

class Ruta:
    def __init__(self, origen, paradas, destino):
        self.origen = origen
        self.paradas = paradas
        self.destino = destino
        self.mejor_ruta = None
        self.mejor_distancia = float('inf')

    # ----------- MÉTODO RECURSIVO PRINCIPAL -----------
    def calcular_mejor_ruta(self):
        self._buscar_ruta_recursiva([], self.paradas)
        return self.mejor_ruta, self.mejor_distancia

    def _buscar_ruta_recursiva(self, ruta_actual, paradas_restantes):
        if not paradas_restantes:
            ruta_completa = [self.origen] + ruta_actual + [self.destino]
            distancia_total = self._calcular_distancia_total(ruta_completa)
            if distancia_total < self.mejor_distancia:
                self.mejor_distancia = distancia_total
                self.mejor_ruta = ruta_completa
            return

        for i, parada in enumerate(paradas_restantes):
            nueva_ruta = ruta_actual + [parada]
            restantes = paradas_restantes[:i] + paradas_restantes[i+1:]
            self._buscar_ruta_recursiva(nueva_ruta, restantes)

    # --------------------------------------------------
    def _calcular_distancia_total(self, ruta):
        total = 0
        for i in range(len(ruta) - 1):
            total += Distancia.calcular(ruta[i], ruta[i+1])
        return total

    def mostrar_detalle(self):
        if not self.mejor_ruta:
            print("Calcular la mejor ruta.")
            return

        print("\n Mejor ruta encontrada:")
        for i in range(len(self.mejor_ruta) - 1):
            a = self.mejor_ruta[i]
            b = self.mejor_ruta[i+1]
            distancia = Distancia.calcular(a, b)
            print(f"De {a.nombre} a {b.nombre}: {distancia:.2f} km")
        print(f"\n Distancia total recorrida: {self.mejor_distancia:.2f} km")
