
from modelos.menu.menu_item import MenuItem

class Beverage(MenuItem):

    def __init__(self, nome: str, preco: float, tamanho: str = ""):
        super().__init__(nome, preco)
        self.tamanho = tamanho


    def __str__(self):
        return f'Bebida: {self._nome.ljust(30)}| Preço: R$ {self._preco:.2f}, Tamanho: {self.tamanho}'


    def apply_discount(self):
        self._preco -= (self._preco * 0.08)