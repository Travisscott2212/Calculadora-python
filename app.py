print("-- Aplicación de Calculadora --")
print("Seleccione la operación:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

operacion = input("Ingrese la operación (1/2/3/4): ")

if operacion == "1":
    print("Has seleccionado Sumar")
elif operacion == "2":
    print("Has seleccionado Restar")
elif operacion == "3":
    print("Has seleccionado Multiplicar")
elif operacion == "4":
    print("Has seleccionado Dividir")
else:
    print("Operación no válida")

num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
resultado = None

if operacion == "1":
    resultado = num1 + num2
elif operacion == "2":
    resultado = num1 - num2
elif operacion == "3":
    resultado = num1 * num2
elif operacion == "4":
    if num2 != 0:
        resultado = num1 / num2
    else:
        print("Error: División por cero no permitida.")
else:
    print("No se puede realizar la operación debido a una selección inválida.")

if resultado is not None:
    print(f"El resultado es: {resultado}")

print("Gracias por usar la calculadora.")

# app.py