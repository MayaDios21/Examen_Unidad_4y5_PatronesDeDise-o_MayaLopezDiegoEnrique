
from model.decorador_herramienta import DecoradorHerramienta


class DecoradorPosicion(DecoradorHerramienta):
    
    def __init__(self, herramienta, nuevo_x, nuevo_y):
        super().__init__(herramienta)
        self.nuevo_x = nuevo_x
        self.nuevo_y = nuevo_y
        self.x = nuevo_x
        self.y = nuevo_y
    
    def dibujar(self):
        h = self._obtener_herramienta_base()
        x_orig, y_orig = h.x, h.y
        
        h.x = self.nuevo_x
        h.y = self.nuevo_y
        
        self.herramienta.dibujar()
        
        h.x = x_orig
        h.y = y_orig
    
    def _obtener_herramienta_base(self):
        h = self.herramienta
        while hasattr(h, 'herramienta'):
            h = h.herramienta
        return h
