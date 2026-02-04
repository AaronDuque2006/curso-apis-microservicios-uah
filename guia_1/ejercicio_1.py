'''
Calculo de ganancia: Como analista junior, debes calcular la ganancia neta de un
producto. Solicita el "Precio de Venta" y el "Costo de Fabricación". Resta el costo del
precio y muestra el resultado. Asegúrate de usar números con decimales (float) para que
el cálculo sea exacto para la contabilidad.
Pista: Los datos que vienen de un input() siempre son texto. Para hacer cálculos, debes
envolver el input en la función float(). Ejemplo: precio = float(input("...")). La ganancia se
obtiene con una resta simple.
'''

def calculo_ganancia(precio_venta: float, costo_fabricacion: float) -> str:
    return f'El total de la ganancia es: {precio_venta - costo_fabricacion:.2f}Bs'
    
print('EJERCICIO Nro. 1')
try:
    precio_venta = float(input('Ingrese el precio de venta: '))
    costo_fabricacion = float(input(f'Ingrese el costo de fabricacion: '))
except ValueError:
    print('Ingrese un valor numerico')
    
print(calculo_ganancia(precio_venta=precio_venta, costo_fabricacion=costo_fabricacion))
