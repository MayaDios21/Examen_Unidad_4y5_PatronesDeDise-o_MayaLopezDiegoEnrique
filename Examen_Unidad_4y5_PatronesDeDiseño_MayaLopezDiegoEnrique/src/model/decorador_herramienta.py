

class DecoradorHerramienta:
    
    def __init__(self, herramienta):
        self.herramienta = herramienta
        self.renderizador = herramienta.renderizador
        # Propagar atributos de la herramienta base
        self.x = herramienta.x
        self.y = herramienta.y
    
    def cambiar_renderizador(self, nuevo_renderizador):
        self.renderizador = nuevo_renderizador
        self.herramienta.cambiar_renderizador(nuevo_renderizador)
    
    def dibujar(self):
        self.herramienta.dibujar()
