def copiar_texto(origen, destino):
    try:
        with open(origen, "r", encoding="utf-8") as f:
            contenido = f.read()
        with open(destino, "w", encoding="utf-8") as f:
            f.write(contenido)
        print("Archivo de texto copiado correctamente")
    except FileNotFoundError:
        print("El archivo de origen no existe")
    except Exception as e:
        print("Error:", e)


def copiar_binario(origen, destino):
    try:
        with open(origen, "rb") as f:
            contenido = f.read()
        with open(destino, "wb") as f:
            f.write(contenido)
        print("Archivo binario copiado correctamente")
    except FileNotFoundError:
        print("El archivo de origen no existe")
    except Exception as e:
        print("Error:", e)

print("=== COPIADOR DE ARCHIVOS ===")
print("1. Copiar archivo de texto")
print("2. Copiar archivo binario")

opcion = input("Seleccione una opción: ")

origen = input("Archivo origen: ")
destino = input("Archivo destino: ")

if opcion == "1":
    copiar_texto(origen, destino)
elif opcion == "2":
    copiar_binario(origen, destino)
else:
    print("Opción no válida")