from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

BLACK_BUN_NAME = "black bun"
BLACK_BUN_PRICE = 100

HOT_SAUCE_NAME = "hot sauce"
HOT_SAUCE_PRICE = 100

CUTLET_NAME = "cutlet"
CUTLET_PRICE = 200

BUN_PARAMS = [
    ("black bun", 100),
    ("red bun", 200.5),
    ("white bun", 0),
]

INGREDIENT_PARAMS = [
    (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
    (INGREDIENT_TYPE_SAUCE, "sour cream", 200.5),
    (INGREDIENT_TYPE_FILLING, "cutlet", 100),
    (INGREDIENT_TYPE_FILLING, "dinosaur", 0),
]

DATABASE_INGREDIENT_PARAMS = [
    (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
    (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
    (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
    (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
    (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
    (5, INGREDIENT_TYPE_FILLING, "sausage", 300),
]

DATABASE_BUN_PARAMS = [
    (0, "black bun", 100),
    (1, "red bun", 200),
    (2, "white bun", 300),
]