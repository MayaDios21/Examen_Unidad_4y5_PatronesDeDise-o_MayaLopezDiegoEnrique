
from model.decorador_herramienta import DecoradorHerramienta


class DecoradorBorde(DecoradorHerramienta):
    
    def __init__(self, herramienta, estilo="solido"):
        super().__init__(herramienta)
        self.estilo = estilo
    
    def dibujar(self):
        pen_original = self.renderizador.t.pensize()
        color_original = self.renderizador.t.color()[0]
        
        if self.estilo == "punteado":
            self.renderizador.t.color(color_original)
            if hasattr(self, 'color'):
                self.renderizador.t.color(self.color)
            else:
                h = self.herramienta
                while hasattr(h, 'herramienta'):
                    if hasattr(h, 'color'):
                        self.renderizador.t.color(h.color)
                        break
                    h = h.herramienta
            self._dibujar_con_puntos()
        
        elif self.estilo == "neon":
            colores_neon = ['yellow', 'cyan', 'magenta']
            h = self._obtener_herramienta_base()
            
            for i, color in enumerate(colores_neon):
                self.renderizador.t.color(color)
                grosor_adaptativo = pen_original + (3 - i) * (2 + pen_original // 2)
                self.renderizador.t.pensize(grosor_adaptativo)
                # Dibujar directamente la herramienta base, sin pasar por decoradores de color
                h.dibujar()
        
        elif self.estilo == "degradado":
            grises = ['#C0C0C0', '#808080', '#404040', '#000000']
            offset_base = max(3, pen_original)
            
            for i, gris in enumerate(grises):
                h = self._obtener_herramienta_base()
                x_orig, y_orig = h.x, h.y
                
                offset = i * offset_base
                h.x = x_orig + offset
                h.y = y_orig - offset
                
                self.renderizador.t.color(gris)
                self.renderizador.t.pensize(max(1, pen_original - i))
                self.herramienta.dibujar()
                
                h.x = x_orig
                h.y = y_orig
        
        else:
            self.herramienta.dibujar()
        
        self.renderizador.t.pensize(pen_original)
        self.renderizador.t.color(color_original)
    
    def _dibujar_con_puntos(self):
        h = self._obtener_herramienta_base()
        pen_size = self.renderizador.t.pensize()
        dot_size = max(5, pen_size * 2)
        
        if hasattr(h, 'radio'):
            self._dibujar_circulo_punteado(h.x, h.y, h.radio, dot_size)
        elif hasattr(h, 'ancho') and hasattr(h, 'alto'):
            self._dibujar_rectangulo_punteado(h.x, h.y, h.ancho, h.alto, dot_size)
        elif hasattr(h, 'lado'):
            self._dibujar_triangulo_punteado(h.x, h.y, h.lado, dot_size)
        elif hasattr(h, 'tamano'):
            self._dibujar_estrella_punteada(h.x, h.y, h.tamano, dot_size)
        elif hasattr(h, 'x2') and hasattr(h, 'y2'):
            self._dibujar_linea_punteada(h.x, h.y, h.x2, h.y2, dot_size)
        else:
            self.herramienta.dibujar()
    
    def _dibujar_linea_punteada(self, x1, y1, x2, y2, dot_size):
        import math
        dist = math.sqrt((x2-x1)**2 + (y2-y1)**2)
        segmentos = int(dist / (dot_size * 3))
        
        color_actual = self.renderizador.t.color()[0]
        self.renderizador.t.penup()
        for i in range(segmentos + 1):
            t = i / segmentos if segmentos > 0 else 0
            x = x1 + (x2 - x1) * t
            y = y1 + (y2 - y1) * t
            self.renderizador.t.goto(x, y)
            self.renderizador.t.color(color_actual)
            self.renderizador.t.dot(dot_size)
    
    def _dibujar_circulo_punteado(self, x, y, radio, dot_size):
        import math
        puntos = max(24, int(radio / 3))
        color_actual = self.renderizador.t.color()[0]
        self.renderizador.t.penup()
        for i in range(puntos):
            angulo = (360 / puntos) * i
            px = x + radio * math.cos(math.radians(angulo))
            py = (y - radio) + radio + radio * math.sin(math.radians(angulo))
            self.renderizador.t.goto(px, py)
            self.renderizador.t.color(color_actual)
            self.renderizador.t.dot(dot_size)
    
    def _dibujar_rectangulo_punteado(self, x, y, ancho, alto, dot_size):
        puntos = []
        paso = max(10, int(dot_size * 2))
        
        for i in range(0, int(ancho), paso):
            puntos.append((x + i, y))
        for i in range(0, int(alto), paso):
            puntos.append((x + ancho, y - i))
        for i in range(int(ancho), 0, -paso):
            puntos.append((x + i, y - alto))
        for i in range(int(alto), 0, -paso):
            puntos.append((x, y - i))
        
        color_actual = self.renderizador.t.color()[0]
        self.renderizador.t.penup()
        for px, py in puntos:
            self.renderizador.t.goto(px, py)
            self.renderizador.t.color(color_actual)
            self.renderizador.t.dot(dot_size)
    
    def _dibujar_triangulo_punteado(self, x, y, lado, dot_size):
        import math
        paso = max(10, int(dot_size * 2))
        puntos = []
        
        for i in range(0, int(lado), paso):
            puntos.append((x + i, y))
        
        for i in range(0, int(lado), paso):
            t = i / lado
            px = x + lado - (lado * t / 2)
            py = y + (lado * math.sin(math.radians(60)) * t)
            puntos.append((px, py))
        
        for i in range(0, int(lado), paso):
            t = i / lado
            px = x + lado / 2 - (lado * t / 2)
            py = y + lado * math.sin(math.radians(60)) - (lado * math.sin(math.radians(60)) * t)
            puntos.append((px, py))
        
        color_actual = self.renderizador.t.color()[0]
        self.renderizador.t.penup()
        for px, py in puntos:
            self.renderizador.t.goto(px, py)
            self.renderizador.t.color(color_actual)
            self.renderizador.t.dot(dot_size)
    
    def _dibujar_estrella_punteada(self, x, y, tamano, dot_size):
        import math
        vertices = []
        angulo_actual = 0
        
        # Calcular los 10 vértices de la estrella
        for i in range(10):
            if i % 2 == 0:
                radio = tamano
            else:
                radio = tamano * 0.382
            
            px = x + radio * math.cos(math.radians(angulo_actual - 90))
            py = y + radio * math.sin(math.radians(angulo_actual - 90))
            vertices.append((px, py))
            angulo_actual += 36
        
        # Dibujar puntos a lo largo de cada arista
        puntos = []
        paso = max(8, int(tamano / 8))
        
        for i in range(10):
            x1, y1 = vertices[i]
            x2, y2 = vertices[(i + 1) % 10]
            
            distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            num_puntos = max(2, int(distancia / paso))
            
            for j in range(num_puntos):
                t = j / num_puntos
                px = x1 + (x2 - x1) * t
                py = y1 + (y2 - y1) * t
                puntos.append((px, py))
        
        color_actual = self.renderizador.t.color()[0]
        self.renderizador.t.penup()
        for px, py in puntos:
            self.renderizador.t.goto(px, py)
            self.renderizador.t.color(color_actual)
            self.renderizador.t.dot(dot_size)
    
    def _obtener_herramienta_base(self):
        h = self.herramienta
        while hasattr(h, 'herramienta'):
            h = h.herramienta
        return h






