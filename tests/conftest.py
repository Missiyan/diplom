import pytest
from praktikum.bun import Bun
from praktikum.database import Database  
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from tests.data import (
    BLACK_BUN_NAME, BLACK_BUN_PRICE,
    HOT_SAUCE_NAME, HOT_SAUCE_PRICE,
    CUTLET_NAME, CUTLET_PRICE,
)
@pytest.fixture
def bun():
    return Bun(BLACK_BUN_NAME, BLACK_BUN_PRICE)

@pytest.fixture
def sauce():
    return Ingredient(INGREDIENT_TYPE_SAUCE, HOT_SAUCE_NAME, HOT_SAUCE_PRICE)

@pytest.fixture
def filling():
    return Ingredient(INGREDIENT_TYPE_FILLING, CUTLET_NAME, CUTLET_PRICE)


@pytest.fixture
def database():
    return Database()