from controllers.rutina_controller import RutinaController


class ConsolaView:

    def __init__(self):

        self.controller = RutinaController()

    def mostrar_menu(self):

        print("\n===== CRUD DE RUTINAS =====")
        print("1. Crear rutina")
        print("2. Ver rutinas")
        print("3. Buscar rutina")
        print("4. Actualizar rutina")
        print("5. Eliminar rutina")
        print("6. Salir")

    def crear_rutina(self):

        print("\n--- Crear Rutina ---")

        id_rutina = int(input("ID: "))
        nombre = input("Nombre: ")
        objetivo = input("Objetivo: ")
        nivel_dificultad = input("Nivel de dificultad: ")
        duracion_minutos = int(input("Duración en minutos: "))
        descripcion = input("Descripción: ")

        resultado = self.controller.crear_rutina(
            id_rutina,
            nombre,
            objetivo,
            nivel_dificultad,
            duracion_minutos,
            descripcion
        )

        if resultado:
            print("Rutina creada correctamente.")
        else:
            print("Error: ya existe una rutina con ese ID.")

    def mostrar_rutinas(self):

        print("\n--- Lista de Rutinas ---")

        rutinas = self.controller.obtener_rutinas()

        if not rutinas:
            print("No hay rutinas registradas.")
            return

        for rutina in rutinas:
            print(rutina)

    def buscar_rutina(self):

        print("\n--- Buscar Rutina ---")

        id_rutina = int(input("Ingrese el ID: "))

        rutina = self.controller.buscar_rutina(id_rutina)

        if rutina:
            print(rutina)
        else:
            print("Rutina no encontrada.")

    def actualizar_rutina(self):

        print("\n--- Actualizar Rutina ---")

        id_rutina = int(input("ID de la rutina: "))

        nombre = input("Nuevo nombre: ")
        objetivo = input("Nuevo objetivo: ")
        nivel_dificultad = input("Nuevo nivel de dificultad: ")
        duracion_minutos = int(input("Nueva duración: "))
        descripcion = input("Nueva descripción: ")

        resultado = self.controller.actualizar_rutina(
            id_rutina,
            nombre,
            objetivo,
            nivel_dificultad,
            duracion_minutos,
            descripcion
        )

        if resultado:
            print("Rutina actualizada correctamente.")
        else:
            print("No se encontró la rutina.")

    def eliminar_rutina(self):

        print("\n--- Eliminar Rutina ---")

        id_rutina = int(input("ID de la rutina a eliminar: "))

        resultado = self.controller.eliminar_rutina(id_rutina)

        if resultado:
            print("Rutina eliminada correctamente.")
        else:
            print("No se encontró la rutina.")