# ControladorPrincipal.py

from Modelo.Tarjeta_Generica import Tarjeta_Normal
from Modelo.Tarjeta_Personalizada import TarjetaPersonalizada
from Modelo.Tarjeta_Subsidio import TarjetaSubsidio
from Modelo.Bici_Publica import BiciPublica


class ControladorPrincipal:
    def __init__(self):
        self.tarjetas_creadas = {}

    def crear_tarjeta(self, tipo, numero):
        """
        Crea una tarjeta según la opción del menú.
        tipo = "1" genérica | "2" personalizada | "3" subsidio | "4" bici pública
        """
        tarjeta = None

        if tipo == "1":
            tarjeta = Tarjeta_Normal(numero)
        elif tipo == "2":
            tarjeta = TarjetaPersonalizada(numero)
        elif tipo == "3":
            tarjeta = TarjetaSubsidio(numero)
        elif tipo == "4":
            tarjeta = BiciPublica(numero)

        if tarjeta:
            self.tarjetas_creadas[numero] = tarjeta
            return tarjeta
        
        return None

    def obtener_tarjeta(self, numero):
        """Obtiene un objeto tarjeta ya existente."""
        return self.tarjetas_creadas.get(numero)

    def ver_numero(self, numero):
        tarjeta = self.obtener_tarjeta(numero)
        if tarjeta:
            tarjeta.numero_tarjeta()  # Este método imprime, no retorna
            return True
        return None

    def consultar_saldo(self, numero):
        tarjeta = self.obtener_tarjeta(numero)
        if tarjeta:
            tarjeta.saldo_tarjeta()  # Este método imprime, no retorna
            return True
        return None

    def recargar_tarjeta(self, numero):
        """Recarga la tarjeta. El método del modelo pide el monto internamente."""
        tarjeta = self.obtener_tarjeta(numero)
        if tarjeta:
            tarjeta.recarga_tarjeta()  # No recibe parámetros
            return True
        return None

    def pagar_viaje(self, numero):
        tarjeta = self.obtener_tarjeta(numero)
        if tarjeta:
            tarjeta.pagar_viaje()
            return True
        return None

    def devolver_bici(self, numero):
        tarjeta = self.obtener_tarjeta(numero)
        if tarjeta and isinstance(tarjeta, BiciPublica):
            tarjeta.devolver_bici()
            return True
        return None