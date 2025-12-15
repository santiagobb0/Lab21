import time
import random
import threading
import asyncio
import multiprocessing

def consulta(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} iniciada (tardará {tiempo}s)")
    time.sleep(tiempo)
    print(f"{nombre} finalizada")

def ejecutar_hilos():
    print("\n=== EJECUCIÓN CON HILOS ===")
    inicio = time.time()

    hilos = []
    for i in range(3):
        hilo = threading.Thread(
            target=consulta,
            args=(f"Consulta {i+1}",)
        )
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

    fin = time.time()
    print(f"Tiempo total: {fin - inicio:.2f}'")

async def consulta_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} iniciada (tardará {tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"{nombre} finalizada")


async def ejecutar_async():
    print("\n=== EJECUCIÓN ASÍNCRONA ===")
    inicio = time.time()

    tareas = [
        consulta_async("Consulta 1"),
        consulta_async("Consulta 2"),
        consulta_async("Consulta 3")
    ]

    await asyncio.gather(*tareas)

    fin = time.time()
    print(f"Tiempo total: {fin - inicio:.2f}'")

def ejecutar_procesos():
    print("\n=== EJECUCIÓN CON PROCESOS ===")
    inicio = time.time()

    procesos = []
    for i in range(3):
        proceso = multiprocessing.Process(
            target=consulta,
            args=(f"Consulta {i+1}",)
        )
        procesos.append(proceso)
        proceso.start()

    for proceso in procesos:
        proceso.join()

    fin = time.time()
    print(f"Tiempo total: {fin - inicio:.2f}'")

def menu():
    print("\n=== MENÚ ===")
    print("1. Ejecutar con HILOS")
    print("2. Ejecutar con ASINCRONIA")
    print("3. Ejecutar con PROCESOS")
    print("4. Ejecutar TODOS")

    return input("Seleccione una opción: ")

if __name__ == "__main__":
    opcion = menu()

    if opcion == "1":
        ejecutar_hilos()
    elif opcion == "2":
        asyncio.run(ejecutar_async())
    elif opcion == "3":
        ejecutar_procesos()
    elif opcion == "4":
        ejecutar_hilos()
        asyncio.run(ejecutar_async())
        ejecutar_procesos()
    else:
        print("Opción inválida")