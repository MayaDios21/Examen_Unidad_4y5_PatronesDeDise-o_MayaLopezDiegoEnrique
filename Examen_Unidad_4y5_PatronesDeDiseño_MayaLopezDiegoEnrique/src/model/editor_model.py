import random
from model.lienzo import Lienzo
from model.estado_renderizador import EstadoSimple, EstadoConRelleno, EstadoConSombra
from model.herramientas import HerramientaLinea, HerramientaCirculo, HerramientaRectangulo, HerramientaTriangulo, HerramientaEstrella
from model.decoradores import DecoradorColor, DecoradorGrosor, DecoradorEtiqueta, DecoradorBorde, DecoradorRotacion, DecoradorPosicion


class EditorModel:
    
    def __init__(self):
        self.lienzo = Lienzo()
        self._estado_renderizador = EstadoSimple()
        self.renderizador_actual = self._estado_renderizador.obtener_renderizador()
        self.nombre_renderizador = self._estado_renderizador.obtener_nombre()
    
    def agregar_figura(self, figura):
        self.lienzo.agregar_figura(figura)
    
    def crear_figura(self, tipo_figura):
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        
        if tipo_figura == "1":
            x2 = random.randint(-200, 200)
            y2 = random.randint(-200, 200)
            return HerramientaLinea(self.renderizador_actual, x, y, x2, y2)
        elif tipo_figura == "2":
            return HerramientaCirculo(self.renderizador_actual, x, y, 50)
        elif tipo_figura == "3":
            return HerramientaRectangulo(self.renderizador_actual, x, y, 80, 60)
        elif tipo_figura == "4":
            return HerramientaTriangulo(self.renderizador_actual, x, y, 70)
        elif tipo_figura == "5":
            return HerramientaEstrella(self.renderizador_actual, x, y, 80)
        return None
    
    def aplicar_decorador_color(self, figura, color):
        return DecoradorColor(figura, color)
    
    def aplicar_decorador_grosor(self, figura, grosor):
        return DecoradorGrosor(figura, grosor)
    
    def aplicar_decorador_etiqueta(self, figura, texto):
        return DecoradorEtiqueta(figura, texto)
    
    def aplicar_decorador_borde(self, figura, estilo="punteado"):
        return DecoradorBorde(figura, estilo)
    
    def aplicar_decorador_rotacion(self, figura, angulo):
        return DecoradorRotacion(figura, angulo)
    
    def aplicar_decorador_posicion(self, figura, x, y):
        return DecoradorPosicion(figura, x, y)
    
    def obtener_color(self, opcion):
        colores = {
            "1": "red",
            "2": "blue",
            "3": "green",
            "4": "yellow",
            "5": "orange",
            "6": "purple"
        }
        return colores.get(opcion, "black")
    
    def cambiar_estado_renderizador(self, opcion):
        if opcion == "1":
            self._estado_renderizador = EstadoSimple()
        elif opcion == "2":
            self._estado_renderizador = EstadoConRelleno()
        elif opcion == "3":
            self._estado_renderizador = EstadoConSombra()
        else:
            return False
        
        self.renderizador_actual = self._estado_renderizador.obtener_renderizador()
        self.nombre_renderizador = self._estado_renderizador.obtener_nombre()
        self.lienzo.cambiar_renderizador_todas(self.renderizador_actual)
        return True
    
    def renderizar_lienzo(self):
        self.lienzo.renderizar_todo()
    
    def limpiar_lienzo(self):
        self.lienzo.limpiar_lienzo()
    
    def cantidad_figuras(self):
        return self.lienzo.cantidad_figuras()
    
    def tiene_figuras(self):
        return self.lienzo.cantidad_figuras() > 0
