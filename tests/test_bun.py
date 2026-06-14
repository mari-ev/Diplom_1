import pytest
from praktikum.bun import Bun

class TestBun:
    """Тесты для класса Bun (булочка для бургера)."""

    @pytest.mark.parametrize("name,price", [
        ("Краторная булка N-200i", 1255.0),
        ("Флюоресцентная булка R2-D3", 988.0),
        ("", 100.0),  # пустое имя
        ("Булка с очень длинным именем " * 5, 50.0)  # длинное имя
    ])
    def test_bun_creation_and_getters(self, name, price):
        """Тест создания булочки и методов get_name/get_price."""
        bun = Bun(name, price)
        assert bun.get_name() == name
        assert bun.get_price() == price
