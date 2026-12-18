class Cliente:

    def __init__(self, nombre, celula):
        self.nombre = nombre
        self.celula = celula

    def __str__(self):
        return f"{self.nombre} - C.I {self.celula}"