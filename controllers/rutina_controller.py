from dao.rutina_dao import RutinaDAO
from models.rutina import Rutina


class RutinaController:

    def __init__(self):

        self.dao = RutinaDAO()

    def crear_rutina(
        self,
        id_rutina,
        nombre,
        objetivo,
        nivel_dificultad,
        duracion_minutos,
        descripcion
    ):

        rutina = Rutina(
            id_rutina,
            nombre,
            objetivo,
            nivel_dificultad,
            duracion_minutos,
            descripcion
        )

        return self.dao.crear_rutina(rutina)

    def obtener_rutinas(self):

        return self.dao.obtener_rutinas()

    def buscar_rutina(self, id_rutina):

        return self.dao.buscar_por_id(id_rutina)

    def actualizar_rutina(
        self,
        id_rutina,
        nombre,
        objetivo,
        nivel_dificultad,
        duracion_minutos,
        descripcion
    ):

        nueva_rutina = Rutina(
            id_rutina,
            nombre,
            objetivo,
            nivel_dificultad,
            duracion_minutos,
            descripcion
        )

        return self.dao.actualizar_rutina(
            id_rutina,
            nueva_rutina
        )

    def eliminar_rutina(self, id_rutina):

        return self.dao.eliminar_rutina(id_rutina)