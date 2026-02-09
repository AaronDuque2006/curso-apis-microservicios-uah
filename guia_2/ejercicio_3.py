"""
The Swiss-Army API Calculator: Diseña un endpoint de cálculo integral que reciba una
operación y dos números. El sistema debe soportar suma, resta, multiplicación, división,
y además, dos operaciones avanzadas: Serie Fibonacci (generar los primeros N números)
y Conversión de Bases (convertir el resultado a Binario y Hexadecimal).
Pista: Para Fibonacci, usa un ciclo while o for con dos variables temporales (a,b). Para las
bases, investiga las funciones integradas bin() y hex().
"""


def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplicacion(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b


def fibonacci(n):
    if n <= 0:
        return "Error: N debe ser mayor que 0"
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i - 1] + fib[i - 2])
        return fib


def conversion(numero, base):
    if base == "bin":
        return bin(numero).removeprefix("0b")
    elif base == "hex":
        return hex(numero).removeprefix("0x")


def main():
    try:
        print("""
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Fibonacci
    6. Conversión
        """)
        opcion = int(input("Ingrese una opción: "))
        match opcion:
            case 1:
                try:
                    a = float(input("Ingrese el primer número: "))
                    b = float(input("Ingrese el segundo número: "))
                    return f"El resultado es: {suma(a, b):.2f}"

                except ValueError:
                    return "Error: Ingrese valores numéricos válidos."

            case 2:
                try:
                    a = float(input("Ingrese el primer número: "))
                    b = float(input("Ingrese el segundo número: "))
                    return f"El resultado es: {resta(a, b):.2f}"
                except ValueError:
                    return "Error: Ingrese valores numéricos válidos."

            case 3:
                try:
                    a = float(input("Ingrese el primer número: "))
                    b = float(input("Ingrese el segundo número: "))
                    return f"El resultado es: {multiplicacion(a, b):.2f}"
                except ValueError:
                    return "Error: Ingrese valores numéricos válidos."

            case 4:
                try:
                    a = float(input("Ingrese el primer número: "))
                    b = float(input("Ingrese el segundo número: "))
                    return f"El resultado es: {division(a, b):.2f}"
                except ValueError:
                    return "Error: Ingrese valores numéricos válidos."

            case 5:
                try:
                    n = int(input("Ingrese el número de términos: "))
                    return f"El resultado es: {fibonacci(n)}"
                except ValueError:
                    return "Error: Ingrese valores numéricos válidos."

            case 6:
                try:
                    numero = int(input("Ingrese el número: "))
                    base = input("Ingrese la base (bin o hex): ")
                    if base != "bin" and base != "hex":
                        return "Error: Ingrese valores numéricos válidos."
                    return f"El resultado es: {conversion(numero, base)}"
                except ValueError:
                    return "Error: Ingrese valores numéricos válidos."

            case _:
                return "Opción inválida."

    except ValueError:
        return "Error: Ingrese valores numéricos válidos."


if __name__ == "__main__":
    print(main())
