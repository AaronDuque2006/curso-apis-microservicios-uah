"""
Protocol Data Converter (Low-Level): Las APIs a menudo se comunican con hardware
que envía datos en sistemas numéricos distintos. Crea un script que reciba un número
decimal y lo transforme a su representación Binaria y Hexadecimal sin usar las funciones
directas de Python (haciendo las divisiones sucesivas manualmente).
Pista: Para binario, divide entre 2 sucesivamente y guarda los residuos. Para
hexadecimal, recuerda que después del 9 vienen las letras A-F
"""


def binario(decimal):
    if decimal == 0:
        return "0"
    binario = ""
    while decimal > 0:
        residuo = decimal % 2
        binario = str(residuo) + binario
        decimal = decimal // 2
    return binario


def hexadecimal(decimal):
    if decimal == 0:
        return "0"
    hexadecimal = ""
    while decimal > 0:
        residuo = decimal % 16
        if residuo < 10:
            hexadecimal = str(residuo) + hexadecimal
        else:
            hexadecimal = chr(residuo - 10 + ord("A")) + hexadecimal
        decimal = decimal // 16
    return hexadecimal


def conversion(decimal: int, base: str) -> str:
    if base == "bin":
        return binario(decimal)
    elif base == "hex":
        return hexadecimal(decimal)


try:
    decimal = int(input("Ingrese un número decimal: "))
    base = input("Ingrese la base (bin o hex): ").lower()
    if base not in ["bin", "hex"]:
        raise ValueError("Base inválida. Debe ser bin o hex.")
    print(conversion(decimal, base))
except ValueError:
    print("Error: Ingrese un número válido.")
