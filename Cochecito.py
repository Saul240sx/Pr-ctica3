class coche:
    def __init__(self):
        self.marca = "Ford"
        self.modelo = "F150"
        self.color = "verde"
        self.velocidad = 0
#acelerar
    def acelerar(self, cantidad: int):
     self.velocidad += cantidad 
     print(f"El coche ha acelerado. Velocidad actual: {self.velocidad} km/h")
#frenar
    def frenar(self, cantidad: int):
       self.velocidad -= cantidad
       print(f"El coche se ha frenado. Velocidad actual {self.velocidad} km/h" )
#mostrar info
    def mostrarInfo(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}, Color: {self.color}, Velocidad: {self.velocidad} km/h") 
        