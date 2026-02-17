class Rectangulo:
    def __init__(self, ancho: float, alto: float):
        self.ancho = ancho
        self.alto = alto

    def calcular_area(self):
        return self.ancho * self.alto

    def calcular_perimetro(self):
        return 2 * (self.ancho + self.alto)

    def mostrar_info(self):
        print(f"Ancho: {self.ancho}, Alto: {self.alto}, Área: {self.calcular_area()}, Perímetro: {self.calcular_perimetro()}")
