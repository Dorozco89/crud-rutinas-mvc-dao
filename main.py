from views.consola_view import ConsolaView


def main():

    view = ConsolaView()

    while True:

        view.mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            view.crear_rutina()

        elif opcion == "2":

            view.mostrar_rutinas()

        elif opcion == "3":

            view.buscar_rutina()

        elif opcion == "4":

            view.actualizar_rutina()

        elif opcion == "5":

            view.eliminar_rutina()

        elif opcion == "6":

            print("Saliendo del sistema...")
            break

        else:

            print("Opción inválida.")


if __name__ == "__main__":

    main()