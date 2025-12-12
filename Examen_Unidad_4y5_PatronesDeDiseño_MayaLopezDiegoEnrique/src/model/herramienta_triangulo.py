
from model.herramienta import Herramienta


class HerramientaTriangulo(Herramienta):
    
    def __init__(self, renderizador, x, y, lado):
        super().__init__(renderizador, x, y)
        self.lado = lado
    
    def dibujar(self):
        self.renderizador.dibujar_triangulo(self.x, self.y, self.lado)
