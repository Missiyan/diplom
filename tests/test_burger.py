import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from helper import build_receipt
from tests.data import BLACK_BUN_NAME, BLACK_BUN_PRICE, HOT_SAUCE_NAME, HOT_SAUCE_PRICE, CUTLET_NAME, CUTLET_PRICE

class TestBurger:

    def test_new_burger_has_no_bun(self):
        burger = Burger()
        assert burger.bun is None

    def test_new_burger_has_empty_ingredients(self):
        burger = Burger()
        assert burger.ingredients == []

    def test_set_buns(self, bun):
        burger = Burger()
        burger.set_buns(bun)
        assert burger.bun is bun

    def test_add_ingredient_increases_count(self, sauce):
        burger = Burger()
        burger.add_ingredient(sauce)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] is sauce

    def test_add_two_ingredients_keeps_order(self, sauce, filling):
        burger = Burger()
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)
        assert burger.ingredients == [sauce, filling]

    def test_remove_ingredient_removes_by_index(self, sauce, filling):
        burger = Burger()
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)
        burger.remove_ingredient(0)
        assert burger.ingredients == [filling]

    def test_move_ingredient_moves_to_new_index(self):
        burger = Burger()
        first, second, third = Mock(), Mock(), Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)
        burger.add_ingredient(third)
        burger.move_ingredient(0, 2)
        assert burger.ingredients == [second, third, first]

    @pytest.mark.parametrize("bun_price, ingredient_prices, expected_price", [
        (100, [], 200),
        (100, [100], 300),
        (100, [100, 200, 300], 800),
        (0, [150], 150),
    ])
    def test_get_price_returns_correct_sum(self, bun_price, ingredient_prices, expected_price):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)

        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt_returns_correct_string(self):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = BLACK_BUN_NAME
        bun.get_price.return_value = BLACK_BUN_PRICE
        burger.set_buns(bun)

        sauce = Mock()
        sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
        sauce.get_name.return_value = HOT_SAUCE_NAME
        sauce.get_price.return_value = HOT_SAUCE_PRICE
        burger.add_ingredient(sauce)

        filling = Mock()
        filling.get_type.return_value = INGREDIENT_TYPE_FILLING
        filling.get_name.return_value = CUTLET_NAME
        filling.get_price.return_value = CUTLET_PRICE
        burger.add_ingredient(filling)

        expected = (
            f"(==== {BLACK_BUN_NAME} ====)\n"
            f"= sauce {HOT_SAUCE_NAME} =\n"
            f"= filling {CUTLET_NAME} =\n"
            f"(==== {BLACK_BUN_NAME} ====)\n"
            "\n"
            f"Price: {BLACK_BUN_PRICE * 2 + HOT_SAUCE_PRICE + CUTLET_PRICE}"
        )
        assert burger.get_receipt() == expected

    def test_get_receipt_with_no_ingredients(self):
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = BLACK_BUN_NAME
        bun.get_price.return_value = BLACK_BUN_PRICE
        burger.set_buns(bun)

        assert burger.get_receipt() == build_receipt(BLACK_BUN_NAME, BLACK_BUN_PRICE * 2)