class Personaje:
    def __init__(self, id_p, nombre, tipo, nivel=1):
        self._id = id_p
        self._nombre = nombre
        self._tipo = tipo
        self.nivel = nivel 
    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @property
    def tipo(self):
        return self._tipo

    @property
    def nivel(self):
        return self._nivel

    @nivel.setter
    def nivel(self, nuevo_nivel):
        if not isinstance(nuevo_nivel, int):
            raise ValueError("El nivel debe ser un número entero.")
        if nuevo_nivel < 1:
            raise ValueError("El nivel no puede ser inferior a 1.")
        self._nivel = nuevo_nivel
    def habilidad_especial(self):
        return "Ataque básico de personaje."

class Guerrero(Personaje):
    def __init__(self, id_p, nombre, nivel=1):
        super().__init__(id_p, nombre, "Guerrero", nivel)

    def habilidad_especial(self):
        return f" Furia Guerrera (Aumenta el daño físico basándose en su nivel {self.nivel})"

class Mago(Personaje):
    def __init__(self, id_p, nombre, nivel=1):
        super().__init__(id_p, nombre, "Mago", nivel)

    def habilidad_especial(self):
        return f" explicion de magia (Consume maná para lanzar un hechizo de nivel {self.nivel})"

class Arquero(Personaje):
    def __init__(self, id_p, nombre, nivel=1):
        super().__init__(id_p, nombre, "Arquero", nivel)

    def habilidad_especial(self):
        return f" buen disparo (Impacto crítico a distancia potenciado al nivel {self.nivel})"