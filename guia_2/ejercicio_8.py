"""
Node Proximity Service: En una red de microservicios, necesitamos saber la distancia
entre dos nodos en un plano cartesiano. Dados los puntos (x1,y1) y (x2,y2), calcula la
distancia euclidiana y devuelve un booleano True si los nodos están a menos de 10
unidades de distancia (Rango de proximidad).
Pista: Usa el Teorema de Pitágoras: distancia=√(𝑥2 − 𝑥1)
2 + (𝑦2 − 𝑦1)
2 Necesitarás
import math para usar math.sqrt()
"""

import math


def node_proximity(x1: float, y1: float, x2: float, y2: float) -> bool:
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return distance < 10


print(node_proximity(1, 1, 2, 2))
