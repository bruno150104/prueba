peso = float(input("Por favor, ingresa tu peso en kilogramos: "))
altura = float(input("Por favor, ingresa tu altura en metros: "))
imc = peso / (altura ** 2)
print(f"Tu índice de masa corporal (IMC) es: {imc:.2f}")
