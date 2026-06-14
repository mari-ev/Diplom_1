import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:
    def setup_method(self):
        """Создаём базовый ингредиент для тестов"""
        self.ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", 100.0)

    @pytest.mark.parametrize(
        "ingredient_type,name,price,expected_type,expected_name,expected_price",
        [
            # Базовые случаи
            (INGREDIENT_TYPE_FILLING, "Сыр", 50.0, INGREDIENT_TYPE_FILLING, "Сыр", 50.0),
            (INGREDIENT_TYPE_SAUCE, "Горчица", 20.0, INGREDIENT_TYPE_SAUCE, "Горчица", 20.0),

            # Граничные случаи
            (INGREDIENT_TYPE_FILLING, "", 75.0, INGREDIENT_TYPE_FILLING, "", 75.0),  # пустое название
            (INGREDIENT_TYPE_SAUCE, "Острый соус", 0.0, INGREDIENT_TYPE_SAUCE, "Острый соус", 0.0),  # нулевая цена
            (INGREDIENT_TYPE_FILLING, "Длинное название", -10.0, INGREDIENT_TYPE_FILLING, "Длинное название", -10.0),  # отрицательная цена


            # Некорректные типы
            (None, "Название", 10.0, None, "Название", 10.0),
            ("INVALID_TYPE", "Название", 10.0, "INVALID_TYPE", "Название", 10.0),
            (123, "Название", 10.0, 123, "Название", 10.0),
        ]
    )
    def test_ingredient_creation(self, ingredient_type, name, price, expected_type, expected_name, expected_price):
        """Тест создания ингредиента с различными комбинациями параметров"""
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == expected_type, f"Тип должен быть {expected_type}, но получен {ingredient.get_type()}"
        assert ingredient.get_name() == expected_name, f"Название должно быть '{expected_name}', но получено '{ingredient.get_name()}'"
        assert ingredient.get_price() == expected_price, f"Цена должна быть {expected_price}, но получена {ingredient.get_price()}"


    def test_identical_ingredients_equality(self):
        """Тест идентичных ингредиентов — проверка равенства объектов"""
        ingredient1 = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", 100.0)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", 100.0)
        assert ingredient1.get_name() == ingredient2.get_name()
        assert ingredient1.get_price() == ingredient2.get_price()
        assert ingredient1.get_type() == ingredient2.get_type()
