import pytest
from praktikum.bun import Bun
from tests.data import BLACK_BUN_NAME, BUN_PARAMS

class TestBun:

    def test_get_name_returns_name(self, bun):
        assert bun.get_name() == BLACK_BUN_NAME

    @pytest.mark.parametrize("name, price", BUN_PARAMS)
    def test_get_price_returns_price(self, name, price):
        bun = Bun(name, price)
        assert bun.get_price() == price