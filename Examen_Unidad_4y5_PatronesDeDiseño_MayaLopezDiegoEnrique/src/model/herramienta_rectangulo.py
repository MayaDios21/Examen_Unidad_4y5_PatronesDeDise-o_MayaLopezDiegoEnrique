
from model.herramienta import Herramienta


class HerramientaRectangulo(Herramienta):
    
    def __init__(self, renderizador, x, y, ancho, alto):
        super().__init__(renderizador, x, y)
        self.ancho = ancho
        self.alto = alto
    
    def dibujar(self):
        self.renderizador.dibujar_rectangulo(self.x, self.y, self.ancho, self.alto)
