from .Tarjeta_Generica import TarjetaGenerica
from .Beneficios import Beneficios

class ParqueaderoPublico(TarjetaGenerica, Beneficios):

    def __init__(self, numero, saldo=0):
        super().__init__(numero, saldo)
        self.tarifa_hora = 2000  # Ejemplo: $2000 por hora
        self.descuento = 0.20    # 20% de descuento por beneficio
        self.vehiculo_en_parqueo = False

    # El "descuento" se aplica al costo total
    def aplicarDescuento(self, costo):
        return int(costo * (1 - self.descuento))

    # Validamos si el usuario tiene beneficio activo
    def validarSubsidio(self):
        # Por ahora asumimos que todas las tarjetas de parquedero tienen beneficio
        return True

    def pagar_viaje(self):
        print("\n🅿️ Registro de entrada al parqueadero...")

        if self.vehiculo_en_parqueo:
            print("⚠️ Ya tienes un vehículo registrado. Primero debes pagar y salir.")
            return
        
        self.vehiculo_en_parqueo = True
        print("✅ Vehículo registrado. Recuerda pagar al salir.")

    def pagar_salida(self, horas):
        print("\n💳 Procesando pago de parqueadero...")

        if not self.vehiculo_en_parqueo:
            print("⚠️ No tienes un vehículo registrado en el parqueadero.")
            return
        
        costo_base = self.tarifa_hora * horas

        if self.validarSubsidio():
            costo_final = self.aplicarDescuento(costo_base)
            print(f"🎟️ Beneficio aplicado. Descuento del {int(self.descuento*100)}%.")
        else:
            costo_final = costo_base
        
        if self.saldo < costo_final:
            print("💸 SALDO INSUFICIENTE. No puedes salir del parqueadero.")
            return
        
        self.saldo -= costo_final
        self.vehiculo_en_parqueo = False

        print(f"✅ Pago realizado por ${costo_final}. Vehículo autorizado para salir.")
        print(f"💰 Saldo actual: ${self.saldo}")