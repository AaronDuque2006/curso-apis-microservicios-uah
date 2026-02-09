"""
Edge Case Latency Auditor: Un analista de datos debe identificar picos de latencia
sospechosos. Escribe un programa que reciba una lista de tiempos de respuesta y
determine si el promedio excede un "Umbral Crítico" (Input del usuario). El resultado
debe ser un booleano que dispare una alerta si el promedio es mayor al umbral o si al
menos un valor individual triplica el promedio.
Pista: Usa sum(lista) / len(lista) para el promedio y un bucle for con una bandera (flag)
para detectar el valor que triplica la media.
"""


def auditor_latencia(tiempos: list[float], umbral: float) -> bool:
    promedio = sum(tiempos) / len(tiempos)

    if promedio > umbral:
        return True

    for tiempo in tiempos:
        if tiempo > promedio * 3:
            return True

    return False


try:
    tiempos = list(
        map(
            float,
            input("Ingrese los tiempos de respuesta separados por comas: ").split(","),
        )
    )
    umbral = float(input("Ingrese el umbral crítico: "))
    print(auditor_latencia(tiempos, umbral))
except ValueError:
    print("Error: Ingrese valores numéricos")
