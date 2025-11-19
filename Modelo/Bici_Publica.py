from .Tarjeta_Generica import TarjetaGenerica
from .Beneficios import Beneficios

class BiciPublica(TarjetaGenerica, Beneficios):
    def __init__(self, numero, saldo=0):
        super().__init__(numero, saldo)
        self.usos_diarios = 0
        self.limite_usos = 4  # Máx 4 préstamos al día
        self.bici_en_uso = False

    # Beneficio: aquí el "descuento" es que no se paga pasaje
    def aplicarDescuento(self):
        return 0  # El uso es gratuito mientras cumpla políticas

    def validarSubsidio(self):
        if self.usos_diarios < self.limite_usos:
            return True
        else:
            return False

    def pagar_viaje(self):
        print("\n🚲 Coloca tu tarjeta en la estación de bicicletas...")

        if self.bici_en_uso:
            print("❌ Ya tienes una bicicleta registrada. Debes devolverla antes de solicitar otra.")
            return

        if not self.validarSubsidio():
            print("🚫 Has alcanzado el límite diario de préstamos de bicicleta.")
            return

        self.bici_en_uso = True
        self.usos_diarios += 1
        
        print("✅ Bicicleta asignada correctamente.")
        print(f"🚴 Usos realizados hoy: {self.usos_diarios}/{self.limite_usos}")

    def devolver_bici(self):
        print("\n🔄 Procesando devolución de bicicleta...")

        if not self.bici_en_uso:
            print("⚠️ No tienes una bicicleta para devolver.")
            return
        
        self.bici_en_uso = False
        print("✅ Bicicleta devuelta correctamente. ¡Gracias por usar Bici Pública!")
