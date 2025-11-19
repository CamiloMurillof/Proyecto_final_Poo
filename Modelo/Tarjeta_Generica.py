# 'abc' se usa para crear clases abstractas 
from abc import ABC, abstractmethod
#Se crea la clase abstracta para la tarjeta genérica
class TarjetaGenerica(ABC):
    def __init__(self, numero, saldo=0): #Se crea el constructor
        #Se inicializan los atributos
        self.numero = numero
        self.saldo = saldo
        self.valor_viaje = 3200  # Valor fijo del pasaje
    #Se crea un método para mostrar el número de la tarjeta
    def numero_tarjeta(self):
        print(f"\n💳 El número de tu tarjeta es: {self.numero}")
    #Se crea un método para mostrar el saldo actualizado de la tarjeta
    def saldo_tarjeta(self):
        print(f"\n💰 Saldo actual: ${self.saldo}")
    #Se crea un método para recargar la tarjeta
    def recarga_tarjeta(self):
        try: 
            valor = int(input("\n💵 Inserte valor a recargar: ")) #Se pide el valor a recargar
            if valor <= 0: #El valor de la recarga no puede ser negativo ni menor a 0
                print("⚠️ La recarga debe ser mayor a 0 pesos.")
            else: #Si es un valor positivo, se suma al saldo actúal
                self.saldo += valor
                print(f"✅ Recarga exitosa. Nuevo saldo de la tarjeta {self.numero}: ${self.saldo}")
        except ValueError: #Si ingresa algo que no es un numero:
            print("❌ Error: debes ingresar un número válido.")
    #Se cobra y descuenta el pasaje

    #Este es el método abstracto
    @abstractmethod
    def pagar_viaje(self):
        pass

class Tarjeta_Normal(TarjetaGenerica):
    def pagar_viaje(self):
        print("\n🚍 Por favor coloca tu tarjeta en el lector...")
        if self.saldo < self.valor_viaje: #Si el saldo actual de la tarjeta es menor al valor del pasaje
            #Se imprime un mensaje que dice saldo insuficiente
            print("💸 SALDO INSUFICIENTE")
        else: #Si no, se resta el valor del pasaje al saldo actual
            self.saldo -= self.valor_viaje
            print("✅ Transacción exitosa.")
            print(f"Saldo restante de la tarjeta {self.numero}: ${self.saldo}") #Se imprime el saldo restante