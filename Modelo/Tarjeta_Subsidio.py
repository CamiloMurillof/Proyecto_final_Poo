#Se importa la clase TarjetaGenerica del archivo Tarjeta_Generica
#Se importa la clase Beneficios junto con sus 2 métodos abstractos
from .Tarjeta_Generica import TarjetaGenerica
from .Beneficios import Beneficios
#Se crea la clase TarjetaSubsidio que hereda de la clase TarjetaGenerica
class TarjetaSubsidio(TarjetaGenerica):
    def __init__(self, numero, saldo=0):
        super().__init__(numero, saldo) #Aquí se heredan los atributos y métodos de la clase padre
        self.valor_viaje = 1600  # Descuento: viaje subsidiado (mitad del valor normal)
        self.subsidios_disponibles = 30 #Tiene derecho a 30 viajes con descuento al mes
    
    #Se crean las clases de los métodos abstractos
    def aplicarDescuento(self):
        return self.valor_viaje

    def validarSubsidio(self):
        return self.subsidios_disponibles > 0
    
    #Se valida el pago del pasaje
    def pagar_viaje(self):
        print("\n🚍 Por favor coloca tu tarjeta en el lector...")
        #Si no tiene viajes con descuento  al mes:
        if not self.validarSubsidio():
            print("❌ No tienes el subsidio de viajes gratis, disponibles.")
            return      
        
        costo = self.aplicarDescuento()
        if self.saldo < costo:
            print("💸 SALDO INSUFICIENTE. Esta tarjeta no permite viajes fiados.")
        else:
            self.saldo -= costo
            self.subsidios_disponibles -= 1
            print(f"✅ Transacción exitosa. Se descontaron ${costo}.")
            print(f"🎟️ Viajes subsidiados restantes: {self.subsidios_disponibles}")
            
        print(f"💰 Saldo actual: ${self.saldo}")