import unittest
import json

from dao.rutina_dao import RutinaDAO
from models.rutina import Rutina


class TestRutinaDAO(unittest.TestCase):

    def setUp(self):

        self.dao = RutinaDAO()

        with open("data/rutinas.json", "w", encoding="utf-8") as archivo:
            json.dump([], archivo)

    def test_crear_rutina_correctamente(self):

        rutina = Rutina(
            1,
            "Rutina Fuerza",
            "Ganar masa muscular",
            "Intermedio",
            60,
            "Rutina enfocada en fuerza"
        )

        resultado = self.dao.crear_rutina(rutina)

        self.assertTrue(resultado)

    def test_crear_rutina_id_duplicado(self):

        rutina1 = Rutina(
            1,
            "Rutina Inicial",
            "Mejorar resistencia",
            "Intermedio",
            50,
            "Rutina básica"
        )

        rutina2 = Rutina(
            1,
            "Rutina Duplicada",
            "Ganar fuerza",
            "Alto",
            70,
            "Rutina avanzada"
        )

        self.dao.crear_rutina(rutina1)

        resultado = self.dao.crear_rutina(rutina2)

        self.assertFalse(resultado)

    def test_obtener_todas_las_rutinas(self):

        rutina1 = Rutina(
            1,
            "Rutina Cardio",
            "Mejorar resistencia",
            "Intermedio",
            45,
            "Entrenamiento cardiovascular"
        )

        rutina2 = Rutina(
            2,
            "Rutina Fuerza",
            "Ganar masa muscular",
            "Alto",
            70,
            "Entrenamiento de fuerza"
        )

        self.dao.crear_rutina(rutina1)
        self.dao.crear_rutina(rutina2)

        rutinas = self.dao.obtener_rutinas()

        self.assertEqual(len(rutinas), 2)

    def test_buscar_rutina_existente_por_id(self):

        rutina = Rutina(
            1,
            "Rutina Funcional",
            "Mejorar movilidad",
            "Intermedio",
            55,
            "Entrenamiento funcional completo"
        )

        self.dao.crear_rutina(rutina)

        resultado = self.dao.buscar_por_id(1)

        self.assertIsNotNone(resultado)

        self.assertEqual(resultado.id_rutina, 1)

    def test_buscar_rutina_inexistente(self):

        rutina = Rutina(
            1,
            "Rutina Básica",
            "Mejorar condición física",
            "Bajo",
            30,
            "Entrenamiento inicial"
        )

        self.dao.crear_rutina(rutina)

        resultado = self.dao.buscar_por_id(99)

        self.assertIsNone(resultado)

    def test_actualizar_rutina_existente(self):

        rutina_original = Rutina(
            1,
            "Rutina Inicial",
            "Mejorar resistencia",
            "Intermedio",
            45,
            "Entrenamiento básico"
        )

        self.dao.crear_rutina(rutina_original)

        rutina_actualizada = Rutina(
            1,
            "Rutina Actualizada",
            "Ganar fuerza",
            "Alto",
            70,
            "Entrenamiento avanzado"
        )

        resultado = self.dao.actualizar_rutina(
            1,
            rutina_actualizada
        )

        rutina_modificada = self.dao.buscar_por_id(1)

        self.assertTrue(resultado)

        self.assertEqual(
            rutina_modificada.nombre,
            "Rutina Actualizada"
        )

    def test_actualizar_rutina_inexistente(self):

        rutina_actualizada = Rutina(
            99,
            "Rutina Fantasma",
            "Objetivo inexistente",
            "Alto",
            90,
            "Rutina que no existe"
        )

        resultado = self.dao.actualizar_rutina(
            99,
            rutina_actualizada
        )

        self.assertFalse(resultado)

    def test_eliminar_rutina_existente(self):

        rutina = Rutina(
            1,
            "Rutina Temporal",
            "Objetivo temporal",
            "Intermedio",
            40,
            "Rutina para prueba de eliminación"
        )

        self.dao.crear_rutina(rutina)

        resultado = self.dao.eliminar_rutina(1)

        rutina_eliminada = self.dao.buscar_por_id(1)

        self.assertTrue(resultado)

        self.assertIsNone(rutina_eliminada)

    def test_eliminar_rutina_inexistente(self):

        rutina = Rutina(
            1,
            "Rutina Base",
            "Mantener condición física",
            "Bajo",
            35,
            "Rutina simple"
        )

        self.dao.crear_rutina(rutina)

        resultado = self.dao.eliminar_rutina(99)

        self.assertFalse(resultado)

    def test_verificar_persistencia_json(self):

        rutina = Rutina(
            1,
            "Rutina Persistencia",
            "Validar almacenamiento",
            "Intermedio",
            60,
            "Rutina para verificar JSON"
        )

        self.dao.crear_rutina(rutina)

        datos_json = self.dao.cargar_rutinas()

        self.assertEqual(len(datos_json), 1)

        self.assertEqual(
            datos_json[0]["nombre"],
            "Rutina Persistencia"
        )

if __name__ == "__main__":

    unittest.main()