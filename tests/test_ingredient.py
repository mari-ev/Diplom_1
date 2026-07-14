import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:
    def setup_method(self):
        """Создаём базовый ингредиент для тестов"""
        self.ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", 100.0)

    @pytest.mark.parametrize("ingredient_type", [
        INGREDIENT_TYPE_FILLING,
        INGREDIENT_TYPE_SAUCE
    ])
    def test_ingredient_type_is_set_correctly(self, ingredient_type):
        ingredient = Ingredient(ingredient_type, "Котлета", 100.0)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize("name", [
        "Сыр",
        "",
        "Очень длинное имя " * 5
    ])
    def test_ingredient_name_is_set_correctly(self, name):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, name, 100.0)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("price", [
        100.0,
        0.0,
        -10.0
    ])
    def test_ingredient_price_is_set_correctly(self, price):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", price)
        assert ingredient.get_price() == price

    def test_identical_ingredients_equality(self):
        """Тест идентичных ингредиентов — проверка равенства объектов"""
        ingredient1 = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", 100.0)
        ingredient2 = Ingredient(INGREDIENT_TYPE_FILLING, "Котлета", 100.0)
        assert ingredient1.get_name() == ingredient2.get_name()
        assert ingredient1.get_price() == ingredient2.get_price()
        assert ingredient1.get_type() == ingredient2.get_type()
