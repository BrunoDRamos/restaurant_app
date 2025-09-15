
from modelos.rating import RestaurantRating
from modelos.menu.menu_item import MenuItem


class Restaurant:
    restaurantes : list = []

    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria
        self._ativo = False
        self._avaliacao = []
        self._cardapio = []

        Restaurant.restaurantes.append(self)


    def __str__(self):
        status = 'Ativo' if self.ativo else 'Inativo'
        return f'Restaurante: {self._nome.ljust(15)} | Categoria: {self._categoria.ljust(15)} | Status: {status}'


    @classmethod
    def restaurant_list(cls):
        print(f'{'RESTAURANTE'.ljust(20)} | {'CATEGORIA'.ljust(20)} | {'AVALIAÇÃO'.ljust(20)} | STATUS')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(20)} | {restaurante._categoria.ljust(20)} | {str(restaurante.average_rating).ljust(20)} | {restaurante.ativo}')


    @property
    def ativo(self):
        return '☒' if self._ativo else '☐'


    def change_status(self):
        self._ativo = not self._ativo


    def receive_rating(self, cliente, nota):
        if nota < 0 or nota <= 5:
            avaliacao = RestaurantRating(cliente, nota)
            self._avaliacao.append(avaliacao)


    @property
    def average_rating(self):
        if not self._avaliacao:
            return '-- (0)'
        total = sum(avaliacao._nota for avaliacao in self._avaliacao)
        media = total / len(self._avaliacao)
        return f'{round(media, 1)} ({len(self._avaliacao)})'


    def add_menu_item(self, item):
        if isinstance(item, (MenuItem)):
            self._cardapio.append(item)

    @property
    def show_menu(self):
        print(f'RESTAURANTE: {self._nome}:')

        for n, item in enumerate(self._cardapio, start=1):

            if hasattr(item, 'descricao'):
                mensagem_prato = f'{n} - Nome: {item._nome.ljust(30)} | Preço: R$ {item._preco:.2f} | Descrição: {item.descricao}'
                print(mensagem_prato)
            elif hasattr(item, 'tamanho'):
                mensagem_bebida = f'{n} - Nome: {item._nome.ljust(30)} | Preço: R$ {item._preco:.2f} | Tamanho: {item.tamanho}'
                print(mensagem_bebida)

        print('\n')