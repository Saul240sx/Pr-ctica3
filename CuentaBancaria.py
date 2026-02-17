
class CuentaBancaria:
    def __init__(self, titular: str):
        self.titular = titular
        self.saldo = 0.0  # Inicialmente 0

    def depositar(self, cantidad: float):
        self.saldo += cantidad
        print(f"Se han depositado {cantidad}. Saldo actual: {self.saldo}")

    def retirar(self, cantidad: float):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Se han retirado {cantidad}. Saldo actual: {self.saldo}")
        else:
            print("Fondos insuficientes.")

    def mostrar_saldo(self):
        print(f"Titular: {self.titular}, Saldo actual: {self.saldo}")
