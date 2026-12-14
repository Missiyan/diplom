import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from tests.data import INGREDIENT_PARAMS

class TestIngredient:

    @pytest.mark.parametrize("ingredient_type, name, price", INGREDIENT_PARAMS)
    def test_get_price_returns_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize("ingredient_type, name", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce"),
        (INGREDIENT_TYPE_FILLING, "cutlet"),
    ])
    def test_get_name_returns_name(self, ingredient_type, name):
        ingredient = Ingredient(ingredient_type, name, 100)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type", [
        INGREDIENT_TYPE_SAUCE,
        INGREDIENT_TYPE_FILLING,
    ])
    def test_get_type_returns_type(self, ingredient_type):
        ingredient = Ingredient(ingredient_type, "test", 100)
        assert ingredient.get_type() == ingredient_type