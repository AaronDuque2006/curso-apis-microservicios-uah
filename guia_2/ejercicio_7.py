"""
Backoff Exponential Algorithm: Cuando un microservicio falla al llamar a otro, se usa
una "Serie Fibonacci" para determinar el tiempo de espera antes de reintentar (1s, 1s,
2s, 3s, 5s...). Crea una función que reciba el número de reintento actual N y devuelva
cuántos segundos debe esperar el sistema según la secuencia de Fibonacci.
Pista: La fórmula es F(n)=F(n−1)+F(n−2). Puedes usar una lista para ir guardando la serie
hasta llegar al índice deseado.
"""


def backoff_exponential(n: int) -> int:
    if n <= 0:
        return "Error: N debe ser mayor que 0"
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i - 1] + fib[i - 2])
        return fib[-1]


print(backoff_exponential(6))
