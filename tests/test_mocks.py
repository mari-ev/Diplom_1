from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient

def create_bun_mock(name="Обычная булочка", price=50.0):
    """Создаёт мок булочки с заданными параметрами."""
    mock = Mock(spec=Bun)
    mock.get_name.return_value = name
    mock.get_price.return_value = price
    return mock

def create_filling_mock(name="Котлета", price=100.0):
    """Создаёт мок начинки (FILLING) с заданными параметрами."""
    mock = Mock(spec=Ingredient)
    mock.get_type.return_value = "FILLING"
    mock.get_name.return_value = name
    mock.get_price.return_value = price
    return mock

def create_sauce_mock(name="Соус чили", price=30.0):
    """Создаёт мок соуса (SAUCE) с заданными параметрами."""
    mock = Mock(spec=Ingredient)
    mock.get_type.return_value = "SAUCE"
    mock.get_name.return_value = name
    mock.get_price.return_value = price
    return mock
