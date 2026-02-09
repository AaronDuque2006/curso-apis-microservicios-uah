"""
Transacción Validada: Un procesador de pagos requiere validar la integridad de las
transacciones antes de su registro. Implementa un flujo que solicite al usuario un método
de pago y su respectiva clave de validación: si es "Pago Móvil", debe poseer exactamente
8 dígitos; si es "Tarjeta", debe poseer 16. El programa debe utilizar estructuras de control
para rechazar entradas con longitudes incorrectas o caracteres no numéricos.
Pista: Necesitas dos validaciones: len(variable) para contar los caracteres y .isdigit() para
asegurar que no metieron letras. Usa un if anidado o operadores lógicos and para verificar
que ambas condiciones se cumplan al mismo tiempo.
"""


def validar_transaccion(metodo_pago: str, clave: str) -> bool:
    if metodo_pago == "pago movil" and len(clave) == 8 and clave.isdigit():
        return True
    elif metodo_pago == "tarjeta" and len(clave) == 16 and clave.isdigit():
        return True
    else:
        return False


metodo_pago = input("Ingrese el método de pago: ").lower()
clave = input("Ingrese la clave de validación (Tarjeta/Pago Movil): ").lower()
if validar_transaccion(metodo_pago, clave):
    print("Transacción válida")
else:
    print("Transacción inválida")
