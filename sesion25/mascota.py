class Mascota:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
        self.energia = 50

    def comer(self):
        if self.energia >= 85:
            self.energia = 100
        else:
            self.energia += 15

    def jugar(self):
        if self.energia <= 20:
            self.energia = 0
        else:
            self.energia -= 20

    def __str__(self):
        return f"""Mascota: {self.nombre}
Especie: {self.especie}
Energia: {self.energia}"""