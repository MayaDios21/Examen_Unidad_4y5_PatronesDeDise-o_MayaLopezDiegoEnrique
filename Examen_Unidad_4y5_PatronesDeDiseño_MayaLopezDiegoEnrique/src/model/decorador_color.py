
from model.decorador_herramienta import DecoradorHerramienta


class DecoradorColor(DecoradorHerramienta):
    
    def __init__(self, herramienta, color):
        super().__init__(herramienta)
        self.color = color
    
    def dibujar(self):
        color_original = self.renderizador.t.color()[0]
        self.renderizador.t.color(self.color)
        self.herramienta.dibujar()
        self.renderizador.t.color(color_original)
