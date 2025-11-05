#crearemos una clase coche con atributos marca, modelo y velocidad.Añadimos los metodos acelerar y frenar
class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = 0

    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"El coche ha acelerado. Velocidad actual: {self.velocidad} km/h")

    def frenar(self, decremento):
        self.velocidad = max(0, self.velocidad - decremento)
        print(f"El coche ha frenado. Velocidad actual: {self.velocidad} km/h")
#situamos dos coches distintos y simulamos un aumento de velocidad diferente para cada uno
coche1 = Coche("Toyota", "Corolla")
coche2 = Coche("Ford", "Mustang")

coche1.acelerar(50)
coche2.acelerar(70)
coche1.frenar(20)
coche2.frenar(30)   





#crearemos una clase CuentaBancaria con metodos depositar, retirar y mostrar_saldo
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, cantidad):
        self.saldo += cantidad
        print(f"Has depositado {cantidad}. Saldo actual: {self.saldo}")

    def retirar(self, cantidad):
        if cantidad > self.saldo:
            print("Fondos insuficientes.")
        else:
            self.saldo -= cantidad
            print(f"Has retirado {cantidad}. Saldo actual: {self.saldo}")

    def mostrar_saldo(self):
        print(f"El saldo de la cuenta de {self.titular} es: {self.saldo}")
#escribiremos un metodo __str__ para mostrar los datos de la cuenta
    def __str__(self):
        return f"CuentaBancaria(titular={self.titular}, saldo={self.saldo})"    

