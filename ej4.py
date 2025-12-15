from ej1 import Rectangulo, Triangulo, Circulo

figuras = []

print("=== INGRESO DE DATOS ===")

print("\nRECTÁNGULO")
base = float(input("Ingrese la base: "))
altura = float(input("Ingrese la altura: "))
figuras.append(Rectangulo(base, altura))

print("\nTRIÁNGULO")
base = float(input("Ingrese la base: "))
altura = float(input("Ingrese la altura: "))
lado1 = float(input("Ingrese el lado 1: "))
lado2 = float(input("Ingrese el lado 2: "))
figuras.append(Triangulo(base, altura, lado1, lado2))

print("\nCÍRCULO")
radio = float(input("Ingrese el radio: "))
figuras.append(Circulo(radio))

print("\n=== RESULTADOS ===")
for figura in figuras:
    print(f"\nFigura: {figura.__class__.__name__}")
    print(f"Área: {figura.area():.2f}")
    print(f"Perímetro: {figura.perimetro():.2f}")