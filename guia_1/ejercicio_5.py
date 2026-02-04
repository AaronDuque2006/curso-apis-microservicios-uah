'''
Bases de datos distribuida: Para optimizar una base de datos distribuida, los registros
deben enviarse a diferentes servidores según su ID único. Desarrolla un componente que
evalúe un número entero N ingresado por consola; si el ID es par, el sistema debe imprimir

"Servidor A", y si es impar, "Servidor B". Este ejercicio evalúa tu comprensión de
operadores aritméticos de residuo y bifurcación lógica simple.
Pista: El operador residuo (%) es tu mejor amigo aquí. Si un número dividido entre 2 deja
un residuo de 0 (n % 2 == 0), es par. Cualquier otro resultado indica que es impar, el
operador % (módulo) devuelve el "sobrante" de una división. En una entrevista, menciona
que esta es la forma más eficiente de balancear cargas de trabajo (sharding) entre
servidores.'''

def balancear_cargas(id: int):
    if id % 2 == 0:
        print("Servidor A")
    else:
        print("Servidor B")
        
try:
    id = int(input("Ingrese el ID del registro: "))
    balancear_cargas(id)
except ValueError:
    print("Error: Ingrese un número entero válido.")
