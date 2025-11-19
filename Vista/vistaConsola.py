
def mostrar_menu():
    """Muestra el menú principal de opciones de creación."""
    print("\n===== 💳 SISTEMA TARJETA TULLAVE 💳 =====")
    print("1. Crear Tarjeta Genérica")
    print("2. Crear Tarjeta Personalizada")
    print("3. Crear Tarjeta de Subsidio")
    print("4. Crear Tarjeta Bici Pública")
    print("5. Salir")
    print("==========================================")

def menu_operaciones(controlador, numero_tarjeta):
    """Bucle de menú para operar sobre una tarjeta ya seleccionada."""
    
    while True:
        print(f"\n--- Menú de operaciones (Tarjeta #{numero_tarjeta}) ---")
        print("1. Ver número de tarjeta")
        print("2. Consultar saldo")
        print("3. Recargar tarjeta")
        print("4. Pagar viaje")
        print("5. Devolver bicicleta (solo para Bici Pública)")
        print("6. Volver al menú principal")
        
        opcion = input("Elige una opción: ")

        if opcion == "1":
            controlador.ver_numero(numero_tarjeta)
            
        elif opcion == "2":
            controlador.consultar_saldo(numero_tarjeta)

        elif opcion == "3":
            # El método recarga_tarjeta del modelo pide el monto internamente
            controlador.recargar_tarjeta(numero_tarjeta)

        elif opcion == "4":
            controlador.pagar_viaje(numero_tarjeta)

        elif opcion == "5":
            resultado = controlador.devolver_bici(numero_tarjeta)
            if resultado is None:
                print("⚠️ Esta opción solo está disponible para tarjetas Bici Pública.")

        elif opcion == "6":
            print("🔙 Volviendo al menú principal...")
            break
            
        else:
            print("⚠️ Opción no válida. Intenta de nuevo.")


def iniciar_aplicacion(controlador):
    """Bucle principal de la aplicación, gestiona la creación de tarjetas."""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion in ["1", "2", "3", "4"]:
            numero = input("👉 Ingresa el número de tu tarjeta (solo un identificador): ")
            
            # Verificar si la tarjeta ya existe
            if controlador.obtener_tarjeta(numero):
                print(f"⚠️ Ya existe una tarjeta con el número {numero}.")
                usar_existente = input("¿Deseas usar la tarjeta existente? (s/n): ")
                if usar_existente.lower() == 's':
                    menu_operaciones(controlador, numero)
                continue
            
            # La Vista usa el controlador para crear la tarjeta
            tarjeta = controlador.crear_tarjeta(opcion, numero)
            
            if tarjeta:
                print(f"✅ Tarjeta creada y lista para usar: {type(tarjeta).__name__}")
                menu_operaciones(controlador, numero)
            else:
                print("⚠️ Error al crear la tarjeta.")

        elif opcion == "5":
            print("\n👋 Gracias por usar el sistema TuLlave. ¡Hasta pronto!")
            break

        else:
            print("⚠️ Opción no válida. Por favor elige entre 1 y 5.")