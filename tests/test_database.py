import pytest
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from praktikum.database import Database

class TestDatabase:
    def setup_method(self):
        """Создаём экземпляр Database перед каждым тестом"""
        self.db = Database()

    def test_initialization_minimum_data(self):
        """Тест инициализации — проверка минимальных требований к данным"""
        assert len(self.db.available_buns()) >= 3
        assert len(self.db.available_ingredients()) >= 6

    def test_return_types(self):
        """Тест типов возвращаемых значений"""
        buns = self.db.available_buns()
        ingredients = self.db.available_ingredients()

        assert isinstance(buns, list)
        assert isinstance(ingredients, list)

        for bun in buns:
            assert isinstance(bun, Bun)
        for ingredient in ingredients:
            assert isinstance(ingredient, Ingredient)

    def test_data_structure(self):
        """Тест структуры данных — проверка корректности полей"""
        buns = self.db.available_buns()
        ingredients = self.db.available_ingredients()

        # Проверка булочек
        for bun in buns:
            name = bun.get_name()
            price = bun.get_price()
            assert isinstance(name, str) and len(name) > 0
            assert isinstance(price, (int, float)) and price >= 0

        # Проверка ингредиентов
        for ingredient in ingredients:
            ingredient_type = ingredient.get_type()
            name = ingredient.get_name()
            price = ingredient.get_price()

            assert ingredient_type in [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING]
            assert isinstance(name, str) and len(name) > 0
            assert isinstance(price, (int, float)) and price >= 0

    def test_returns_original_buns_list(self):
        """Тест, что available_buns() возвращает исходный список из Database"""
        original_buns = self.db.available_buns()
        initial_count = len(original_buns)
        original_buns.append(Mock(spec=Bun))
        current_buns = self.db.available_buns()
        assert len(current_buns) == initial_count + 1

    def test_returns_original_ingredients_list(self):
        """Тест, что available_ingredients() возвращает исходный список из Database"""
        original_ingredients = self.db.available_ingredients()
        initial_count = len(original_ingredients)
        original_ingredients.append(Mock(spec=Ingredient))
        current_ingredients = self.db.available_ingredients()
        assert len(current_ingredients) == initial_count + 1
