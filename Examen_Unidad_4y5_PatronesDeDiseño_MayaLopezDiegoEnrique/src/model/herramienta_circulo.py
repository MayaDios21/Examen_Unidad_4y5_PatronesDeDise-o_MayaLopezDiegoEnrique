
from model.herramienta import Herramienta


class HerramientaCirculo(Herramienta):
    
    def __init__(self, renderizador, x, y, radio):
        super().__init__(renderizador, x, y)
        self.radio = radio
    
    def dibujar(self):
        self.renderizador.dibujar_circulo(self.x, self.y, self.radio)
