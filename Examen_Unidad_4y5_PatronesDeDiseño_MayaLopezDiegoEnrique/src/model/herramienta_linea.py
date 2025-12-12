
from model.herramienta import Herramienta


class HerramientaLinea(Herramienta):
    
    def __init__(self, renderizador, x1, y1, x2, y2):
        super().__init__(renderizador, x1, y1)
        self.x2 = x2
        self.y2 = y2
    
    def dibujar(self):
        self.renderizador.dibujar_linea(self.x, self.y, self.x2, self.y2)
