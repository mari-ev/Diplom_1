import pytest
from tests.test_mocks import create_bun_mock, create_filling_mock, create_sauce_mock
from praktikum.burger import Burger

class TestBurger:
    def setup_method(self):
        """Создаём базовые моки перед каждым тестом"""
        self.bun_mock = create_bun_mock()
        self.filling_mock = create_filling_mock()
        self.sauce_mock = create_sauce_mock()
        self.burger = Burger()
        
    def test_initial_state_cannot_calculate_price(self):
        """
        Проверяем, что пустой бургер не позволяет рассчитать цену.
        Не проверяем атрибуты (bun is None), а проверяем поведение метода.
        """
        with pytest.raises(AttributeError):
            self.burger.get_price()

    def test_set_buns(self):
        """Тест установки булочки"""
        self.burger.set_buns(self.bun_mock)
        assert self.burger.bun == self.bun_mock

    def test_add_ingredient(self):
        """Тест добавления ингредиента"""
        self.burger.add_ingredient(self.filling_mock)
        assert len(self.burger.ingredients) == 1
        assert self.burger.ingredients[0] == self.filling_mock

    def test_remove_ingredient(self):
        """Тест удаления ингредиента по индексу"""
        self.burger.set_buns(self.bun_mock)
        self.burger.add_ingredient(self.filling_mock)
        self.burger.add_ingredient(self.sauce_mock)

        self.burger.remove_ingredient(0)  # Удаляем первый ингредиент (котлету)

        assert len(self.burger.ingredients) == 1
        assert self.burger.ingredients[0] == self.sauce_mock

    def test_remove_ingredient_index_error(self):
        """Тест ошибки при удалении ингредиента с некорректным индексом"""
        with pytest.raises(IndexError):
            self.burger.remove_ingredient(0)  # Попытка удалить из пустого списка


    def test_move_ingredient(self):
        """Тест перемещения ингредиента"""
        self.burger.set_buns(self.bun_mock)
        ing1 = create_filling_mock(name="Ингредиент 1", price=40.0)
        ing2 = create_sauce_mock(name="Ингредиент 2", price=20.0)

        self.burger.add_ingredient(ing1)
        self.burger.add_ingredient(ing2)

        self.burger.move_ingredient(1, 0)  # Перемещаем второй ингредиент на первую позицию

        assert self.burger.ingredients[0].get_name() == "Ингредиент 2"
        assert self.burger.ingredients[1].get_name() == "Ингредиент 1"

    def test_move_ingredient_index_error(self):
        """Тест ошибки при перемещении ингредиента с некорректными индексами"""
        with pytest.raises(IndexError):
            self.burger.move_ingredient(5, 0)  # Индекс 5 не существует

    def test_get_price_with_bun_and_ingredients(self):
        """Тест расчёта цены бургера с булочкой и ингредиентами"""
        self.burger.set_buns(self.bun_mock)
        self.burger.add_ingredient(self.filling_mock)
        self.burger.add_ingredient(self.sauce_mock)

        expected_price = 50.0 * 2 + 100.0 + 30.0  # Булочка*2 + котлета + соус
        assert self.burger.get_price() == expected_price

    def test_get_price_without_bun(self):
        """Тест расчёта цены без установленной булочки"""
        self.burger.add_ingredient(self.filling_mock)

        with pytest.raises(AttributeError):
            self.burger.get_price()

    def test_get_receipt_with_all_components(self):
        """Тест формирования чека с булочками и ингредиентами"""
        self.burger.set_buns(self.bun_mock)
        self.burger.add_ingredient(self.filling_mock)
        self.burger.add_ingredient(self.sauce_mock)

        receipt = self.burger.get_receipt()

        # Проверяем основные компоненты чека (без \n в конце)
        assert "(==== Обычная булочка ====)" in receipt
        assert "= filling Котлета =" in receipt
        assert "= sauce Соус чили =" in receipt
        expected_price = self.burger.get_price()
        assert f"Price: {expected_price}" in receipt


    def test_get_receipt_without_ingredients(self):
        """Тест чека для бургера только с булочками"""
        self.burger.set_buns(self.bun_mock)

        receipt = self.burger.get_receipt()

        expected_lines = [
            "(==== Обычная булочка ====)",
            "(==== Обычная булочка ====)",
            "",  # пустая строка между булочками и ценой
            f"Price: {self.bun_mock.get_price() * 2}"
        ]
        expected_receipt = '\n'.join(expected_lines)

        assert receipt == expected_receipt

    def test_get_receipt_empty_burger(self):
        """Тест чека для полностью пустого бургера"""
        # В пустом бургере bun == None, что вызывает AttributeError в get_receipt
        # Ожидаем корректную обработку этого случая
        with pytest.raises(AttributeError, match="'NoneType' object has no attribute 'get_name'"):
            self.burger.get_receipt()
