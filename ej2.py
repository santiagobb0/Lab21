class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Libro '{self.titulo}' prestado")
        else:
            print(f"Libro '{self.titulo}' no disponible")

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"Libro '{self.titulo}' devuelto")
        else:
            print("El libro ya estaba disponible")

    def mostrar(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"{self.titulo} | {self.autor} | {self.anio} | {estado}")

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanio_mb):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanio_mb = tamanio_mb

    def prestar(self):
        print(f"Libro digital '{self.titulo}' siempre disponible")

    def mostrar(self):
        print(f"{self.titulo} | {self.autor} | {self.anio} | Digital ({self.formato})")

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self):
        tipo = input("¿Libro físico o digital? (f/d): ").lower()
        titulo = input("Título: ").strip()
        autor = input("Autor: ").strip()

        while True:
            anio = input("Año: ")
            if anio.isdigit():
                anio = int(anio)
                break
            print("Año inválido")

        if tipo == "d":
            formato = input("Formato (PDF/EPUB): ")
            tamanio = float(input("Tamaño en MB: "))
            libro = LibroDigital(titulo, autor, anio, formato, tamanio)
        else:
            libro = Libro(titulo, autor, anio)

        self.libros.append(libro)
        print("Libro agregado")

    def listar_libros(self):
        if not self.libros:
            print("No hay libros")
            return

        print("\nLISTA DE LIBROS")
        for libro in self.libros:
            libro.mostrar()

    def prestar_libro(self):
        titulo = input("Título del libro a prestar: ")
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                libro.prestar()
                return
        print("Libro no encontrado")

    def devolver_libro(self):
        titulo = input("Título del libro a devolver: ")
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                libro.devolver()
                return
        print("Libro no encontrado")

    def buscar_por_autor(self):
        autor = input("Autor a buscar: ")
        encontrados = False
        for libro in self.libros:
            if libro.autor.lower() == autor.lower():
                libro.mostrar()
                encontrados = True
        if not encontrados:
            print("No se encontraron libros de ese autor")

    def estadisticas(self):
        total = len(self.libros)
        disponibles = sum(1 for l in self.libros if l.disponible)
        prestados = total - disponibles

        print("\nESTADÍSTICAS")
        print(f"Total de libros: {total}")
        print(f"Disponibles: {disponibles}")
        print(f"Prestados: {prestados}")

def menu():
    print("\n===== MENÚ BIBLIOTECA =====")
    print("1. Agregar libro")
    print("2. Listar libros")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Buscar por autor")
    print("6. Ver estadísticas")
    print("7. Salir")

biblioteca = Biblioteca()

while True:
    menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        biblioteca.agregar_libro()
    elif opcion == "2":
        biblioteca.listar_libros()
    elif opcion == "3":
        biblioteca.prestar_libro()
    elif opcion == "4":
        biblioteca.devolver_libro()
    elif opcion == "5":
        biblioteca.buscar_por_autor()
    elif opcion == "6":
        biblioteca.estadisticas()
    elif opcion == "7":
        print("FIN")
        break
    else:
        print("Opción inválida")