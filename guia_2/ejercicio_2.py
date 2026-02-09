"""
Geometric Topology Microservice: Un servicio de mapas necesita clasificar zonas de
cobertura representadas por triángulos. Dados tres ángulos internos, desarrolla un
algoritmo que determine si el área de cobertura es un Triángulo Equilátero (3 ángulos
iguales), Isósceles (2 iguales), Escaleno (todos distintos) o si incluye un Ángulo Recto
(90°).
"""


def clasificar_triangulo(angulo1: int, angulo2: int, angulo3: int) -> str:
    total_angulos = angulo1 + angulo2 + angulo3
    if total_angulos != 180:
        return "Ángulos inválidos"

    if angulo1 == angulo2 == angulo3:
        return "Equilátero"
    elif angulo1 == angulo2 or angulo1 == angulo3 or angulo2 == angulo3:
        return "Isósceles"
    elif angulo1 == 90 or angulo2 == 90 or angulo3 == 90:
        return "Rectángulo"
    else:
        return "Escaleno"


try:
    angulo1 = int(input("Ingrese el primer ángulo: "))
    angulo2 = int(input("Ingrese el segundo ángulo: "))
    angulo3 = int(input("Ingrese el tercer ángulo: "))
    print(clasificar_triangulo(angulo1, angulo2, angulo3))
except ValueError:
    print("Error: Ingrese valores numéricos válidos.")
