from geopy.distance import geodesic

class Distancia:
    @staticmethod
    def calcular(origen, destino):
        return geodesic((origen.lat, origen.lon), (destino.lat, destino.lon)).kilometers
