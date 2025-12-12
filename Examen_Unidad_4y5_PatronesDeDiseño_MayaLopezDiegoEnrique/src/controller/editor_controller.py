from model.editor_model import EditorModel
from view.editor_view import EditorView


class EditorController:
    
    def __init__(self):
        self.model = EditorModel()
        self.view = EditorView()
    
    def ejecutar(self):
        continuar = True
        
        while continuar:
            self.view.mostrar_menu_principal(
                self.model.cantidad_figuras(),
                self.model.nombre_renderizador
            )
            
            opcion = self.view.solicitar_opcion_principal()
            
            if opcion == "1":
                self.agregar_figura()
            elif opcion == "2":
                self.cambiar_renderizador()
            elif opcion == "3":
                self.renderizar_lienzo()
            elif opcion == "4":
                self.limpiar_lienzo()
            elif opcion == "5":
                continuar = False
                self.view.mostrar_mensaje_exito("¡Gracias por usar el Editor Gráfico!")
            else:
                self.view.mostrar_mensaje_error("Opción inválida")
            
            if continuar and opcion != "5":
                self.view.pausar()
    
    def agregar_figura(self):
        self.view.mostrar_menu_figuras()
        opcion = self.view.solicitar_opcion_figura()
        
        figura = self.model.crear_figura(opcion)
        
        if figura is None:
            self.view.mostrar_mensaje_error("Figura inválida")
            return
        
        figura = self._aplicar_decoradores(figura)
        
        self.model.agregar_figura(figura)
        self.view.mostrar_mensaje_exito(f"Figura agregada al lienzo (Total: {self.model.cantidad_figuras()})")
        
        self.renderizar_lienzo()
    
    def _aplicar_decoradores(self, figura):
        self.view.mostrar_menu_decoradores()
        
        if self.view.solicitar_confirmacion("¿Aplicar color?"):
            self.view.mostrar_menu_colores()
            opcion_color = self.view.solicitar_opcion_color()
            color = self.model.obtener_color(opcion_color)
            figura = self.model.aplicar_decorador_color(figura, color)
        
        if self.view.solicitar_confirmacion("¿Cambiar grosor?"):
            grosor = int(self.view.solicitar_grosor())
            figura = self.model.aplicar_decorador_grosor(figura, grosor)
        
        if self.view.solicitar_confirmacion("¿Agregar etiqueta?"):
            texto = self.view.solicitar_etiqueta()
            figura = self.model.aplicar_decorador_etiqueta(figura, texto)
        
        if self.view.solicitar_confirmacion("¿Agregar borde especial?"):
            self.view.mostrar_mensaje("\n1. Punteado  2. Neón  3. Degradado")
            estilo_opcion = self.view.solicitar_opcion_color()
            estilos = {"1": "punteado", "2": "neon", "3": "degradado"}
            estilo = estilos.get(estilo_opcion, "punteado")
            figura = self.model.aplicar_decorador_borde(figura, estilo)
        
        if self.view.solicitar_confirmacion("¿Aplicar rotación?"):
            angulo = int(self.view.solicitar_angulo())
            figura = self.model.aplicar_decorador_rotacion(figura, angulo)
        
        if self.view.solicitar_confirmacion("¿Cambiar posición?"):
            x = int(input("Nueva posición X (-300 a 300): "))
            y = int(input("Nueva posición Y (-200 a 200): "))
            figura = self.model.aplicar_decorador_posicion(figura, x, y)
        
        return figura
    
    def cambiar_renderizador(self):
        self.view.mostrar_menu_renderizadores()
        opcion = self.view.solicitar_opcion_renderizador()
        
        if self.model.cambiar_estado_renderizador(opcion):
            self.view.mostrar_mensaje_exito(f"Renderizador cambiado a: {self.model.nombre_renderizador}")
        else:
            self.view.mostrar_mensaje_error("Renderizador inválido")
    
    def renderizar_lienzo(self):
        if not self.model.tiene_figuras():
            self.view.mostrar_mensaje_error("El lienzo está vacío")
            return
        
        self.view.mostrar_mensaje_renderizando(self.model.cantidad_figuras())
        self.model.renderizar_lienzo()
        self.view.mostrar_mensaje_exito("Renderizado completado.")
    
    def limpiar_lienzo(self):
        if self.view.solicitar_confirmacion("¿Está seguro de limpiar el lienzo?"):
            self.model.limpiar_lienzo()
            self.view.mostrar_mensaje_exito("Lienzo limpiado")
        else:
            self.view.mostrar_mensaje_error("Operación cancelada")
