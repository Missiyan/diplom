import pytest
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from tests.data import DATABASE_BUN_PARAMS, DATABASE_INGREDIENT_PARAMS

class TestDatabase:

    def test_available_buns_returns_three_buns(self, database):
        assert len(database.available_buns()) == 3

    @pytest.mark.parametrize("index, expected_name, expected_price", DATABASE_BUN_PARAMS)
    def test_available_buns_contains_expected_buns(
        self, database, index, expected_name, expected_price):
        bun = database.available_buns()[index]
        assert bun.get_name() == expected_name
        assert bun.get_price() == expected_price

    def test_available_ingredients_returns_six_ingredients(self, database):
        assert len(database.available_ingredients()) == 6

    @pytest.mark.parametrize("ingredient_type, expected_count", [
        (INGREDIENT_TYPE_SAUCE, 3),
        (INGREDIENT_TYPE_FILLING, 3),
    ])
    def test_available_ingredients_contains_expected_type_count(
        self, database, ingredient_type, expected_count
    ):
        ingredients = database.available_ingredients()
        filtered = [i for i in ingredients if i.get_type() == ingredient_type]
        assert len(filtered) == expected_count

    @pytest.mark.parametrize(
        "index, expected_type, expected_name, expected_price",
        DATABASE_INGREDIENT_PARAMS,
    )
    def test_available_ingredients_contains_expected_ingredients(
        self, database, index, expected_type, expected_name, expected_price
    ):
        ingredient = database.available_ingredients()[index]
        assert ingredient.get_type() == expected_type
        assert ingredient.get_name() == expected_name
        assert ingredient.get_price() == expected_price