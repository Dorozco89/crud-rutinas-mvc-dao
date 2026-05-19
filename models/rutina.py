class Rutina:

    def __init__(
        self,
        id_rutina,
        nombre,
        objetivo,
        nivel_dificultad,
        duracion_minutos,
        descripcion
    ):

        self.id_rutina = id_rutina
        self.nombre = nombre
        self.objetivo = objetivo
        self.nivel_dificultad = nivel_dificultad
        self.duracion_minutos = duracion_minutos
        self.descripcion = descripcion

    def to_dict(self):

        return {
            "id_rutina": self.id_rutina,
            "nombre": self.nombre,
            "objetivo": self.objetivo,
            "nivel_dificultad": self.nivel_dificultad,
            "duracion_minutos": self.duracion_minutos,
            "descripcion": self.descripcion
        }

    def __str__(self):

        return (
            f"ID: {self.id_rutina} | "
            f"Nombre: {self.nombre} | "
            f"Objetivo: {self.objetivo} | "
            f"Dificultad: {self.nivel_dificultad} | "
            f"Duración: {self.duracion_minutos} min | "
            f"Descripción: {self.descripcion}"
        )