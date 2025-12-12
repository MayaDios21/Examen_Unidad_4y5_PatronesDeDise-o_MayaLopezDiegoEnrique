import os

class Menu:
    
    @staticmethod
    def limpiar_consola():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def mostrar_menu_principal(cantidad_figuras, nombre_renderizador):
        Menu.limpiar_consola()
        print("╔════════════════════════════════════════╗")
        print("║           EDITOR GRÁFICO               ║")
        print("╚════════════════════════════════════════╝")
        print(f"Renderizador actual: {nombre_renderizador}")
        print(f"Figuras en lienzo: {cantidad_figuras}")
        print("────────────────────────────────────────")
        print("1. Agregar figura")
        print("2. Cambiar renderizador")
        print("3. Renderizar lienzo")
        print("4. Limpiar lienzo")
        print("5. Salir")
        print("────────────────────────────────────────")
    
    @staticmethod
    def mostrar_menu_figuras():
        print("\n═══ FIGURAS DISPONIBLES ═══")
        print("1. Línea")
        print("2. Círculo")
        print("3. Rectángulo")
        print("4. Triángulo")
        print("5. Estrella")
    
    @staticmethod
    def mostrar_menu_renderizadores():
        print("\n═══ RENDERIZADORES (Patrón Bridge) ═══")
        print("1. Simple (sin efectos)")
        print("2. Con Relleno")
        print("3. Con Sombra")
    
    @staticmethod
    def mostrar_menu_decoradores():
        print("\n═══ DECORADORES (Efectos) ═══")
    
    @staticmethod
    def mostrar_menu_colores():
        print("\nColores disponibles:")
        print("1. Rojo    2. Azul     3. Verde")
        print("4. Amarillo 5. Naranja 6. Morado")
    
    @staticmethod
    def solicitar_opcion(mensaje="Seleccione una opción: "):
        return input(mensaje)
    
    @staticmethod
    def solicitar_confirmacion(mensaje):
        respuesta = input(f"{mensaje} (S/N): ").upper()
        return respuesta == "S"
    
    @staticmethod
    def pausar():
        input("\nPresione Enter para continuar...")
    
    @staticmethod
    def mostrar_mensaje(mensaje):
        print(f"\n{mensaje}")