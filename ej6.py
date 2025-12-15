import json

equipos = []

cantidad = int(input("Ingrese el número de equipos: "))

for i in range(cantidad):
    print(f"\nEquipo {i + 1}")
    nombre = input("Nombre: ")
    pais = input("País: ")
    ataque = int(input("Nivel de ataque: "))
    defensa = int(input("Nivel de defensa: "))

    equipos.append({
        "Nombre": nombre,
        "pais": pais,
        "nivelAtaque": ataque,
        "nivelDefensa": defensa
    })

json_equipos = json.dumps(equipos, indent=4, ensure_ascii=False)

print("\n=== LISTA DE EQUIPOS ===")
print(json_equipos)