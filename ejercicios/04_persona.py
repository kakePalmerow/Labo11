class Persona:
    def __init__(self, nombre, edad, carrera):
        if edad < 0:
            raise ValueError("La edad no puede ser un numero negativo.")
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def presentarse(self) -> str:
        return f"Hola, soy {self.nombre}, tengo {self.edad} anios y estudio {self.carrera}."

    def cumplir_anios(self) -> None:
        self.edad += 1

    def es_mayor_de_edad(self) -> bool:
        return self.edad >= 18


persona_1 = Persona("Ana", 17, "Fotografia")
persona_2 = Persona("Andres", 21, "Economia")

print(persona_1.presentarse())
print(persona_2.presentarse())

print(persona_1.es_mayor_de_edad()) #False
persona_1.cumplir_anios()
print(persona_1.es_mayor_de_edad()) #True
