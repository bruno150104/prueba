num1 = int(input("Ingresa el primer número entero (distinto de 0): "))
num2 = int(input("Ingresa el segundo número entero (distinto de 0): "))
if num1 == 0 or num2 == 0:
    print("Ambos números deben ser distintos de 0. Inténtalo de nuevo.")
suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2
division = num1 / num2
print(f"\nResultados:")
print(f"Suma: {num1} + {num2} = {suma}")
print(f"Resta: {num1} - {num2} = {resta}")
print(f"Multiplicación: {num1} * {num2} = {multiplicacion}")
print(f"División: {num1} / {num2} = {division:.2f}")