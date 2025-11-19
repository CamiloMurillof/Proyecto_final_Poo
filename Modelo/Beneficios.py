# 'abc' se usa para crear clases abstractas 
from abc import ABC, abstractmethod
#Se crea la clase abstracta llamada Beneficios
class Beneficios(ABC):
    #Se crea un método abstracto para aplicar un descuento
    @abstractmethod
    def aplicarDescuento():
        pass
    #Se crea el segundo método abstracto
    @abstractmethod
    def validarSubsidio():
        pass