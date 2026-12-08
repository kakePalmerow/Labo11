class Persona:
    def __init__(self, nombre: str, edad: int, carrera: str):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def es_mayor_de_edad(self) -> bool:
        return self.edad >= 18

personas = [
    Persona("Ana", 17, "Ingeniería"),
    Persona("Andres", 20, "Diseño"),
    Persona("Mohammed", 19, "Ingeniería"),
    Persona("Mclovin", 22, "Medicina"),
]

carrera = "Ingeniería"
mayores_de_edad = 0
filtradas_por_carrera = []
suma_edades = 0

for persona in personas:
    print(persona.nombre)
    if persona.es_mayor_de_edad():
        mayores_de_edad += 1
    if persona.carrera == carrera:
        filtradas_por_carrera.append(persona.nombre)
    suma_edades += persona.edad

promedio_edad = suma_edades / len(personas)

print(f"Mayores de edad: {mayores_de_edad}")
print(f"Estudiantes de ingenieria: {filtradas_por_carrera}")
print(f"Promedio de edad: {promedio_edad}")