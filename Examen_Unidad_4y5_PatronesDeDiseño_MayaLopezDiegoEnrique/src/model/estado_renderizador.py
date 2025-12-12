from abc import ABC, abstractmethod
from model.renderizadores import RenderizadorSimple, RenderizadorConRelleno, RenderizadorConSombra


class EstadoRenderizador(ABC):
    
    @abstractmethod
    def obtener_renderizador(self):
        pass
    
    @abstractmethod
    def obtener_nombre(self):
        pass


class EstadoSimple(EstadoRenderizador):
    
    def __init__(self):
        self._renderizador = RenderizadorSimple()
    
    def obtener_renderizador(self):
        return self._renderizador
    
    def obtener_nombre(self):
        return "Simple"


class EstadoConRelleno(EstadoRenderizador):
    
    def __init__(self):
        self._renderizador = RenderizadorConRelleno()
    
    def obtener_renderizador(self):
        return self._renderizador
    
    def obtener_nombre(self):
        return "Con Relleno"


class EstadoConSombra(EstadoRenderizador):
    
    def __init__(self):
        self._renderizador = RenderizadorConSombra()
    
    def obtener_renderizador(self):
        return self._renderizador
    
    def obtener_nombre(self):
        return "Con Sombra"
