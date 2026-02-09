"""
Payload Integrity Checksum: Para asegurar que un mensaje de una API no fue alterado,
se calcula la suma de los valores ASCII de sus caracteres. Crea un script que reciba un
string, sume el valor numérico de cada carácter y determine si el resultado es un
número par (indicativo de "Paquete Íntegro" en este ejemplo ficticio).
Pista: Usa la función ord(caracter) para obtener el valor numérico de una letra y un
acumulador dentro de un ciclo for.
"""


def payload_integrity_checksum(message: str) -> bool:
    checksum = 0
    for char in message:
        checksum += ord(char)
    return checksum % 2 == 0


print(payload_integrity_checksum("hola"))
