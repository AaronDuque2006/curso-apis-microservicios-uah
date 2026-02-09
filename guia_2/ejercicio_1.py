"""
API Health-Check Validator: En una arquitectura de microservicios, un "Health Check"
determina si un servicio está apto para recibir tráfico. Implementa una función que
reciba tres variables: latencia (ms), uso_cpu (%) y estado_db (booleano). El sistema debe
devolver un único valor booleano True solo si la latencia es menor a 200ms, el CPU está
por debajo del 80% y la base de datos está conectada; de lo contrario, devuelve False.
Pista: Usa operadores lógicos (and, <, ==) para transformar estas condiciones de negocio
en una sola línea de retorno booleano.
"""


def health_check(latencia: int, uso_cpu: int, estado_db: bool) -> bool:
    return latencia < 200 and uso_cpu < 80 and estado_db


try:
    latencia = int(input("Ingrese la latencia en ms: "))
    uso_cpu = int(input("Ingrese el uso del CPU en %: "))
    estado_db = input("Ingrese el estado de la base de datos (True/False): ")
    estado_db = estado_db.lower() == "true"
    print(health_check(latencia, uso_cpu, estado_db))
except ValueError:
    print("Error: Ingrese valores numéricos válidos.")
