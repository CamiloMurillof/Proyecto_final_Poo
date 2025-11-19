#Se importa la clase TarjetaGenerica del archivo Tarjeta_Generica
from .Tarjeta_Generica import TarjetaGenerica 
#Se crea la clase TarjetaPersonalizada que hereda de la clase TarjetaGenerica
class TarjetaPersonalizada(TarjetaGenerica): 
    def __init__(self, numero, saldo=0):
        super().__init__(numero, saldo) #Aquí se heredan los atributos y métodos de la clase padre
        self.limite_fiado = -6400  # Puede deber hasta 2 viajes (2 x 3200)
    #Se valida el pago del pasaje
    def pagar_viaje(self):
        print("\n🚍 Por favor coloca tu tarjeta en el lector...")
        if self.saldo >= self.valor_viaje:
            # Pago normal
            self.saldo -= self.valor_viaje
            print("✅ Transacción exitosa.")
        elif self.saldo - self.valor_viaje >= self.limite_fiado:
            # Puede viajar fiado (saldo negativo permitido)
            self.saldo -= self.valor_viaje
            print("⚠️ Viaje a crédito registrado.")
        else:
            # No puede viajar, límite de deuda alcanzado
            print("🚫 No puedes viajar: alcanzaste el límite de viajes fiados.")
            
        print(f"💰 Saldo actual: ${self.saldo}")
