import pytest
from unittest.mock import patch
from tests.test_mocks import create_bun_mock, create_filling_mock, create_sauce_mock
from praktikum.praktikum import main

class TestPraktikumMain:
    @patch('praktikum.praktikum.Database')
    @patch('builtins.print')
    def test_main_orchestration(self, mock_print, mock_database):
        """
        Тест оркестрации main(): проверяем, что main корректно запрашивает данные
        из БД, собирает бургер и печатает результат.

        ВАЖНО: Содержимое чека НЕ проверяется здесь. Оно покрыто юнит‑тестами
        класса Burger (test_get_receipt_*). Это соответствует правилу:
        юнит‑тест не должен тестировать полный сквозной сценарий.
        """
        mock_db_instance = mock_database.return_value

        # Создаём мок булочки
        mock_bun = create_bun_mock(name="Test Bun", price=100)

        # Создаём 6 ингредиентов, чередуя начинки и соусы
        mock_ingredients = [
            create_filling_mock(name="Ingredient0", price=50),
            create_sauce_mock(name="Ingredient1", price=50),
            create_filling_mock(name="Ingredient2", price=50),
            create_sauce_mock(name="Ingredient3", price=50),
            create_filling_mock(name="Ingredient4", price=50),
            create_sauce_mock(name="Ingredient5", price=50)
        ]

        # Конфигурируем моки базы данных
        mock_db_instance.available_buns.return_value = [mock_bun]
        mock_db_instance.available_ingredients.return_value = mock_ingredients

        # Вызываем тестируемую функцию
        main()

        # Проверяем только вызовы (оркестрацию)
        assert mock_db_instance.available_buns.call_count == 1
        assert mock_db_instance.available_ingredients.call_count == 1

        # Проверяем, что print был вызван один раз
        assert mock_print.call_count == 1

    @patch('praktikum.praktikum.Database')
    @patch('builtins.print')
    def test_main_with_empty_database(self, mock_print, mock_database):
        """Тест main() с пустой базой данных"""
        mock_db_instance = mock_database.return_value
        mock_db_instance.available_buns.return_value = []
        mock_db_instance.available_ingredients.return_value = []

        with pytest.raises(IndexError):
            main()  # Должен вызвать IndexError при buns[0]


    @patch('praktikum.praktikum.Database')
    @patch('builtins.print')
    def test_main_with_single_bun_and_no_ingredients(self, mock_print, mock_database):
        """Тест с одной булочкой и без ингредиентов"""
        mock_db_instance = mock_database.return_value

        # Используем фабричную функцию для создания булочки
        mock_bun = create_bun_mock(name="Single Bun", price=80)
        mock_db_instance.available_buns.return_value = [mock_bun]
        mock_db_instance.available_ingredients.return_value = []

        with pytest.raises(IndexError):
            main()  # Ошибки при обращении к ingredients[1] и т. д.
