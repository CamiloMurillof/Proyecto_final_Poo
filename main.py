# main.py

from Controlador.ControladorPrincipal import ControladorPrincipal
from Vista.vistaConsola import iniciar_aplicacion

if __name__ == "__main__":
    # 1. Crear el objeto ControladorPrincipal (el cerebro)
    controlador = ControladorPrincipal() 
    
    # 2. Entregar el control a la Vista para que comience la interacción
    iniciar_aplicacion(controlador)