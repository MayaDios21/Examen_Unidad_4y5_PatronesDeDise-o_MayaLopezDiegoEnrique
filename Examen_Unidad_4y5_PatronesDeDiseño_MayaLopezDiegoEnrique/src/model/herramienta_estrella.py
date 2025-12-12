
from model.herramienta import Herramienta


class HerramientaEstrella(Herramienta):
    
    def __init__(self, renderizador, x, y, tamano):
        super().__init__(renderizador, x, y)
        self.tamano = tamano
    
    def dibujar(self):
        self.renderizador.dibujar_estrella(self.x, self.y, self.tamano)
