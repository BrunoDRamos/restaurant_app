
from modelos.restaurant import Restaurant

from modelos.menu.dish import Dish
from modelos.menu.beverage import Beverage


restaurante_praca = Restaurant('restaurante da praça', 'Comida Caseira')
restaurante_italiano = Restaurant('Bella Italia', 'Comida Italiana')
restaurante_mexicano = Restaurant('El Mexicano', 'Comida Mexicana')
restaurante_arabe = Restaurant('O Árabe', 'Comida Árabe')

bebida_suco = Beverage('Suco de Laranja', 8.50, '300ml')
bebida_cerveja = Beverage('Cerveja Heineken', 12.00, '600ml')
prato_pizza = Dish('Pizza de Calabresa', 45.00, 'Mussarela e calabresa fatiada')
prato_esfira = Dish('Esfira de Carne', 6.00, 'Carne temperada com especiarias')

bebida_suco.apply_discount()
bebida_cerveja.apply_discount()
prato_pizza.apply_discount()

restaurante_arabe.add_menu_item(prato_esfira)
restaurante_arabe.add_menu_item(bebida_suco)
restaurante_italiano.add_menu_item(prato_pizza)
restaurante_italiano.add_menu_item(bebida_cerveja)


def main():
    restaurante_arabe.show_menu
    restaurante_italiano.show_menu


if __name__ == "__main__":
    main()