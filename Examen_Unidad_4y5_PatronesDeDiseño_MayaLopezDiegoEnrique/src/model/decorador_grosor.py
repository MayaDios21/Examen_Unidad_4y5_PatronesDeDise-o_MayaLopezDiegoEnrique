
from model.decorador_herramienta import DecoradorHerramienta


class DecoradorGrosor(DecoradorHerramienta):
    
    def __init__(self, herramienta, grosor):
        super().__init__(herramienta)
        self.grosor = grosor
    
    def dibujar(self):
        grosor_original = self.renderizador.t.pensize()
        self.renderizador.t.pensize(self.grosor)
        self.herramienta.dibujar()
        self.renderizador.t.pensize(grosor_original)
