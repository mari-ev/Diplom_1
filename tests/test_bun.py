import pytest
from praktikum.bun import Bun

class TestBun:
    """Тесты для класса Bun (булочка для бургера)."""

    def test_constructor_saves_data(self):
        """Проверяем, что конструктор корректно сохраняет имя и цену."""
        bun = Bun("Краторная булка N-200i", 1255.0)
        assert bun.name == "Краторная булка N-200i"
        assert bun.price == 1255.0

    @pytest.mark.parametrize("name", [
        "Флюоресцентная булка R2-D3",
        "",
        "Булка " * 20
    ])
    def test_get_name_returns_correct_value(self, name):
        """
        Проверяем только метод get_name().
        Цена фиксирована (99.0), чтобы изолировать проверку имени.
        """
        bun = Bun(name, 99.0)
        assert bun.get_name() == name

    def test_get_price_returns_correct_value(self):
        """
        Проверяем только метод get_price().
        В текущей реализации класса нет валидации цены, поэтому одного теста
        с обычной ценой достаточно, чтобы подтвердить работу метода.
        """
        bun = Bun("Обычная булка", 100.0)
        assert bun.get_price() == 100.0
