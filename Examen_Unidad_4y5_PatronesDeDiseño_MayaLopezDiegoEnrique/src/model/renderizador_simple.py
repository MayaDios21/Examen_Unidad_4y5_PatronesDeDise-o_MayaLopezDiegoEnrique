
import turtle
from model.renderizador_interfaz import IRenderizador
from model.lienzo import obtener_screen, obtener_turtle


class RenderizadorSimple(IRenderizador):
    
    def __init__(self):
        screen = obtener_screen()
        self.t = obtener_turtle()
    
    def dibujar_linea(self, x1, y1, x2, y2):
        self.t.penup()
        self.t.goto(x1, y1)
        self.t.pendown()
        self.t.goto(x2, y2)
    
    def dibujar_circulo(self, x, y, radio):
        self.t.penup()
        self.t.goto(x, y - radio)
        self.t.pendown()
        self.t.circle(radio)
    
    def dibujar_rectangulo(self, x, y, ancho, alto):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()
        for _ in range(2):
            self.t.forward(ancho)
            self.t.right(90)
            self.t.forward(alto)
            self.t.right(90)
    
    def dibujar_triangulo(self, x, y, lado):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()
        for _ in range(3):
            self.t.forward(lado)
            self.t.left(120)
    
    def dibujar_estrella(self, x, y, tamano):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()
        for _ in range(5):
            self.t.forward(tamano)
            self.t.right(144)
