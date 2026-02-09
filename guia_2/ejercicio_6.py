"""
Microservice Auth-Token Guard: Las APIs de seguridad validan tokens según reglas
complejas. Desarrolla un validador que reciba un token (string) y devuelva True si: 1)
Tiene más de 12 caracteres, 2) Contiene al menos un número y 3) No empieza con la
palabra "TEST".
Pista: Usa len(), el método .isdigit() dentro de un bucle para buscar números, y el
método .startswith() para la última validación.
"""


def validador_token(token: str) -> bool:
    if (
        len(token) > 12
        and any(x.isdigit() for x in token)
        and not token.startswith("TEST")
    ):
        return True
    return False


token = input("Ingrese el token: ")
if validador_token(token):
    print("Token válido")
else:
    print("Token inválido")
