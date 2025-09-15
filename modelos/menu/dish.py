
from modelos.menu.menu_item import MenuItem

class Dish(MenuItem):

    def __init__(self, nome: str, preco: float, descricao: str = ""):
        super().__init__(nome, preco)
        self.descricao = descricao


    def __str__(self):
        return f'Prato: {self._nome.ljust(30)} | Preço: R$ {self._preco:.2f} | Descrição: {self.descricao}'


    def apply_discount(self):
        self._preco -= (self._preco * 0.05)
