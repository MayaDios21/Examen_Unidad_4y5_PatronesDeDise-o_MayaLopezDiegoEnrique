
from model.decorador_herramienta import DecoradorHerramienta


class DecoradorRotacion(DecoradorHerramienta):
    
    def __init__(self, herramienta, angulo):
        super().__init__(herramienta)
        self.angulo = angulo
    
    def dibujar(self):
        heading_original = self.renderizador.t.heading()
        self.renderizador.t.setheading(self.angulo)
        self.herramienta.dibujar()
        self.renderizador.t.setheading(heading_original)
