'''
Formato de Reportes: Un reporte de ventas debe verse profesional. Tienes tres variables:
producto, cantidad y precio. Tu tarea es imprimir una sola línea que diga: "Venta de
[producto]: [cantidad] unidades a un precio de $[precio] cada una", usando f-strings para
que el código sea limpio y moderno.
Pista: Las f-strings te permiten hacer cálculos o dar formato dentro de las llaves. Ejemplo:
print(f"Total: ${precio * cantidad}"). Recuerda que el texto fuera de las llaves {} se
imprimirá tal cual lo escribas.'''

def formatear_reportes(producto:str, cantidad:int, precio:float) -> str:
    return f'Venta de {producto}: {cantidad} unidades a un precio de ${precio:.2f} cada una'
    
print('Ejercicio 3')
try:
    producto = input('Ingrese el nombre del producto: ')
    cantidad = int(input('Ingrese la cantidad vendida: '))
    precio = float(input('Ingrese el precio unitario: '))
    print(formatear_reportes(producto=producto, cantidad=cantidad, precio=precio))
except ValueError:
    print('Error: Ingrese valores válidos.')
    