import turtle

_screen_compartida = None
_turtle_compartida = None

def obtener_screen():
    global _screen_compartida
    if _screen_compartida is None:
        _screen_compartida = turtle.Screen()
        _screen_compartida.title("🎨 Editor Gráfico")
        _screen_compartida.bgcolor("white")
        _screen_compartida.setup(width=800, height=600)
        try:
            _screen_compartida.getcanvas().get_tk_widget().winfo_toplevel().lift()
        except:
            pass
    return _screen_compartida

def obtener_turtle():
    global _turtle_compartida
    if _turtle_compartida is None:
        screen = obtener_screen()
        _turtle_compartida = turtle.Turtle()
        _turtle_compartida.speed(0)
    return _turtle_compartida

def limpiar_turtle():
    global _turtle_compartida
    t = obtener_turtle()
    t.clear()
    t.penup()
    t.goto(0, 0)
    t.pendown()

class Lienzo:
    
    def __init__(self):
        self.figuras = []
        self.screen = obtener_screen()
    
    def configurar_pantalla(self):
        self.screen = obtener_screen()
    
    def agregar_figura(self, figura):
        self.figuras.append(figura)
    
    def renderizar_todo(self):
        self.limpiar_pantalla()
        for figura in self.figuras:
            figura.dibujar()
        self.screen.update()
        try:
            self.screen.getcanvas().get_tk_widget().winfo_toplevel().lift()
        except:
            pass
    
    def limpiar_pantalla(self):
        limpiar_turtle()
        self.screen.bgcolor("white")
    
    def limpiar_lienzo(self):
        self.figuras.clear()
        self.limpiar_pantalla()
    
    def cambiar_renderizador_todas(self, nuevo_renderizador):
        for figura in self.figuras:
            figura.cambiar_renderizador(nuevo_renderizador)
    
    def cantidad_figuras(self):
        return len(self.figuras)
    
    def mantener_ventana_abierta(self):
        try:
            self.screen.update()
        except:
            pass