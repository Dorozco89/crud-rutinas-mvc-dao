import json

from models.rutina import Rutina


class RutinaDAO:

    def __init__(self):

        self.archivo = "data/rutinas.json"

    def cargar_rutinas(self):

        with open(self.archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        return datos

    def guardar_rutinas(self, rutinas):

        with open(self.archivo, "w", encoding="utf-8") as archivo:
            json.dump(
                rutinas,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    def crear_rutina(self, rutina):

        rutinas = self.cargar_rutinas()

        for r in rutinas:

            if r["id_rutina"] == rutina.id_rutina:
                return False

        rutinas.append(rutina.to_dict())

        self.guardar_rutinas(rutinas)

        return True

    def obtener_rutinas(self):

        datos = self.cargar_rutinas()

        rutinas = []

        for r in datos:

            rutina = Rutina(
                r["id_rutina"],
                r["nombre"],
                r["objetivo"],
                r["nivel_dificultad"],
                r["duracion_minutos"],
                r["descripcion"]
            )

            rutinas.append(rutina)

        return rutinas

    def buscar_por_id(self, id_rutina):

        rutinas = self.obtener_rutinas()

        for rutina in rutinas:

            if rutina.id_rutina == id_rutina:
                return rutina

        return None

    def actualizar_rutina(self, id_rutina, nueva_rutina):

        rutinas = self.cargar_rutinas()

        for i, rutina in enumerate(rutinas):

            if rutina["id_rutina"] == id_rutina:

                rutinas[i] = nueva_rutina.to_dict()

                self.guardar_rutinas(rutinas)

                return True

        return False

    def eliminar_rutina(self, id_rutina):

        rutinas = self.cargar_rutinas()

        for rutina in rutinas:

            if rutina["id_rutina"] == id_rutina:

                rutinas.remove(rutina)

                self.guardar_rutinas(rutinas)

                return True

        return False