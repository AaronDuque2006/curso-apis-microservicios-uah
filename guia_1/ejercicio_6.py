"""
Backend Logistico Dinamico: Diseña el backend de una aplicación de transporte que
calcule costos en tiempo real. El usuario selecciona un tipo de vehículo (Pickup: $6.00,
Gandola: $$7.00, Mudanza: $10.00$) y define una distancia en kilómetros. El sistema debe
aplicar un recargo de $1.50 por cada kilómetro recorrido y generar un reporte final que
deslose el precio base, el costo por distancia y el monto total facturado.
Pista: Si usas Python 3.10 o superior, intenta implementar una estructura match-case en
lugar de muchos if-elif. Es más legible para menús de selección. Asegúrate de convertir la
entrada de la distancia a float para permitir kilómetros parciales (ej. 5.5 km).
"""


def calcular_costo(distancia: float, tipo_vehiculo: str) -> str:
    match tipo_vehiculo:
        case "pickup":
            precio_base = 6.00
        case "gandola":
            precio_base = 7.00
        case "mudanza":
            precio_base = 10.00
        case _:
            raise ValueError("Tipo de vehículo no válido")

    recargo_por_km = 1.50
    costo_distancia = distancia * recargo_por_km
    monto_total = precio_base + costo_distancia

    return f"Precio base: ${precio_base:.2f}\nCosto por distancia: ${costo_distancia:.2f}\nMonto total: ${monto_total:.2f}"


try:
    distancia = float(input("Ingrese la distancia en kilómetros: "))
    tipo_vehiculo = input(
        "Seleccione el tipo de vehículo (pickup, gandola, mudanza): "
    ).lower()
    resultado = calcular_costo(distancia, tipo_vehiculo)
    print(resultado)

except ValueError:
    print("Error: Ingrese una distancia válida.")
except KeyError:
    print("Error: Tipo de vehículo no válido.")
