"""
Microservice Rate-Limiter Logic: Un sistema de Rate Limiting permite un máximo de
solicitudes por segundo. Crea un programa que transforme la siguiente lógica en código:
"Si el usuario es 'Premium', permite hasta 1000 peticiones; si es 'Standard', permite 100.
Si el servidor está en 'Mantenimiento' (Booleano), permite 0 para todos". El programa
debe recibir el tipo de usuario y el estado del servidor, devolviendo el límite permitido.
Pista: Prioriza la condición de 'Mantenimiento'. Si es True, el límite es 0
inmediatamente, sin importar el tipo de usuario.
"""


def rate_limit(user_type: str, maintenance: bool) -> int:
    if maintenance:
        return 0
    if user_type == "Premium":
        return 1000
    return 100


try:
    user_type = input("Ingrese el tipo de usuario (Premium/Standard): ")
    if user_type not in ["Premium", "Standard"]:
        raise ValueError("Tipo de usuario no válido")

    maintenance = input("¿El servidor está en mantenimiento? (True/False): ")
    if maintenance not in ["True", "False"]:
        raise ValueError("Estado del servidor no válido")
    print(rate_limit(user_type, maintenance == "True"))
except ValueError as e:
    print(f"Error: {e}")
