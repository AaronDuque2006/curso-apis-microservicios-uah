'''
Calculo de ganancia: Como analista junior, debes calcular la ganancia neta de un
producto. Solicita el "Precio de Venta" y el "Costo de Fabricación". Resta el costo del
precio y muestra el resultado. Asegúrate de usar números con decimales (float) para que
el cálculo sea exacto para la contabilidad.
Pista: Los datos que vienen de un input() siempre son texto. Para hacer cálculos, debes
envolver el input en la función float(). Ejemplo: precio = float(input("...")). La ganancia se
obtiene con una resta simple.
'''
def solicitar_valores() -> str:
    nombre = input('Ingrese su nombre: ')    
    cargo = input('Ingrese su cargo: ')
    if nombre.isdigit() or cargo.isdigit():
        return 'Ingrese cadena de caracteres'
        
    return f'Bienvenido, {nombre} al sistema de Cargo: {cargo}'

print('Ejercicio Nro 2')
print(solicitar_valores())