"""
DataSet de Sensores: Estás trabajando con un dataset de sensores climáticos que envían
datos en grados Celsius, pero el motor analítico global requiere la escala Fahrenheit.
Implementa un algoritmo que reciba una lista de valores flotantes y devuelva una nueva
lista con la conversión aplicada mediante la fórmula: F = (C * 9/5) + 32. El reto consiste en
procesar la colección completa sin alterar los datos originales (inmutabilidad).
Pista: Tienes dos caminos. El básico: crear una lista vacía fahrenheit = [], usar un ciclo for
para recorrer la de Celsius y hacer .append() del resultado. El avanzado (Analista Senior):
usar una List Comprehension para hacerlo en una sola línea.
"""


def convertir_celsius_fahrenheit(celsius: list[float]) -> list[float]:
    return [(c * 9 / 5) + 32 for c in celsius]


grados_celsius = [25.0, 30.0, 15.0, 10.0]
fahrenheit = convertir_celsius_fahrenheit(grados_celsius)
print(fahrenheit)
