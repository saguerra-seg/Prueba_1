

def Multiplicacion(calculo):
    a, b = map(int, calculo.split('*'))
    return a * b

calculo = input("Calculadora iniciada, coloca los número que vas a multiplicar: ").strip()

if  calculo.replace('*', '').isdigit() and '*' in calculo:
    print(f"El resultado es: {Multiplicacion(calculo)}")
else:
    print("Entrada no válida. Por favor, introduce dos números separados por un asterisco (*).")
    

def main():
    while True: