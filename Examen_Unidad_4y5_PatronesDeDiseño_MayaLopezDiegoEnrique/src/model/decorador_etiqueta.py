
from model.decorador_herramienta import DecoradorHerramienta


class DecoradorEtiqueta(DecoradorHerramienta):
    
    def __init__(self, herramienta, texto):
        super().__init__(herramienta)
        self.texto = texto
    
    def dibujar(self):
        self.herramienta.dibujar()
        
        x_pos, y_pos = self._obtener_posicion_actual()
        
        self.renderizador.t.penup()
        self.renderizador.t.goto(x_pos, y_pos + 30)
        self.renderizador.t.write(self.texto, align="center", font=("Arial", 10, "normal"))
    
    def _obtener_posicion_actual(self):
        h = self.herramienta
        while hasattr(h, 'herramienta'):
            if hasattr(h, 'nuevo_x') and hasattr(h, 'nuevo_y'):
                return h.nuevo_x, h.nuevo_y
            h = h.herramienta
        return h.x, h.y
