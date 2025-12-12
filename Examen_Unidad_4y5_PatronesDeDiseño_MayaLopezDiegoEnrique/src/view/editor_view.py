from view.menu import Menu


class EditorView:
    
    def mostrar_menu_principal(self, cantidad_figuras, nombre_renderizador):
        Menu.mostrar_menu_principal(cantidad_figuras, nombre_renderizador)
    
    def solicitar_opcion_principal(self):
        return Menu.solicitar_opcion()
    
    def mostrar_menu_figuras(self):
        Menu.mostrar_menu_figuras()
    
    def solicitar_opcion_figura(self):
        return Menu.solicitar_opcion("Seleccione figura: ")
    
    def mostrar_menu_renderizadores(self):
        Menu.mostrar_menu_renderizadores()
    
    def solicitar_opcion_renderizador(self):
        return Menu.solicitar_opcion("Seleccione renderizador: ")
    
    def mostrar_menu_decoradores(self):
        Menu.mostrar_menu_decoradores()
    
    def mostrar_menu_colores(self):
        Menu.mostrar_menu_colores()
    
    def solicitar_opcion_color(self):
        return Menu.solicitar_opcion("Seleccione color: ")
    
    def solicitar_grosor(self):
        return Menu.solicitar_opcion("Grosor (1-10): ")
    
    def solicitar_etiqueta(self):
        return Menu.solicitar_opcion("Texto de la etiqueta: ")
    
    def solicitar_angulo(self):
        return Menu.solicitar_opcion("Ángulo de rotación (0-360): ")
    
    def solicitar_confirmacion(self, mensaje):
        return Menu.solicitar_confirmacion(mensaje)
    
    def mostrar_mensaje(self, mensaje):
        Menu.mostrar_mensaje(mensaje)
    
    def pausar(self):
        Menu.pausar()
    
    def mostrar_mensaje_exito(self, mensaje):
        self.mostrar_mensaje(f"✓ {mensaje}")
    
    def mostrar_mensaje_error(self, mensaje):
        self.mostrar_mensaje(f"✗ {mensaje}")
    
    def mostrar_mensaje_renderizando(self, cantidad):
        self.mostrar_mensaje(f"🎨 Renderizando {cantidad} figura(s)...")
