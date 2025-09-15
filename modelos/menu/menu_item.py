
from abc import ABC, abstractmethod

class MenuItem(ABC):

    def __init__(self, nome: str, preco: float):
        self._nome = nome
        self._preco = preco


    @abstractmethod
    def apply_discount(self):
        pass

