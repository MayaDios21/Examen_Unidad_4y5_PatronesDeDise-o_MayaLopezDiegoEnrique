

class Herramienta:
    
    def __init__(self, renderizador, x, y):
        self.renderizador = renderizador
        self.x = x
        self.y = y
    
    def cambiar_renderizador(self, nuevo_renderizador):
        self.renderizador = nuevo_renderizador
    
    def dibujar(self):
        pass
