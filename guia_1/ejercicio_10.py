"""
Criptografia (Loops): En criptografía, los "números perfectos" son aquellos cuya suma de
divisores (excluyendo el número mismo) es igual al número original. Escribe una función
que reciba un número entero positivo y determine si cumple con esta propiedad. Este reto
exige un uso eficiente de bucles for y acumuladores lógicos para procesar todos los
posibles divisores.
Pista: Necesitas una variable "acumuladora" que empiece en 0. Usa un for i in range(1,
numero):. Si numero % i == 0, significa que i es un divisor, así que lo sumas a tu
acumulador. Al final del bucle, comprueba si la suma == numero
"""


def es_numero_perfecto(numero: int) -> bool:
    acumulador = 0
    for i in range(1, numero):
        if numero % i == 0:
            acumulador += i
    return acumulador == numero


numero = int(input("Ingrese un número entero positivo: "))

if es_numero_perfecto(numero):
    print(f"{numero} es un número perfecto")
else:
    print(f"{numero} no es un número perfecto")
