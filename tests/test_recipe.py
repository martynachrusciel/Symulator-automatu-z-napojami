import pytest

from vending.domain.errors import InvalidIngredientError, InvalidRecipeError
from vending.domain.recipe import Recipe


@pytest.fixture
def latte():
    return Recipe({"kawa": 18, "mleko": 150, "woda": 30})


def test_ingredients_are_normalized():
    assert Recipe({" KAWA ": 18}).ingredients == {"kawa": 18}


def test_empty_recipe_rejected():
    with pytest.raises(InvalidRecipeError):
        Recipe({})


@pytest.mark.parametrize("amount", [0, -1, 2.5, True])
def test_invalid_amount_rejected(amount):
    with pytest.raises(InvalidIngredientError):
        Recipe({"kawa": amount})


def test_ingredients_returns_copy(latte):
    data = latte.ingredients
    data["kawa"] = 999
    assert latte.ingredients["kawa"] == 18


def test_scaled_multiplies_amounts_and_keeps_original(latte):
    big = latte.scaled(1.3)
    assert big.ingredients == {"kawa": 23, "mleko": 195, "woda": 39}
    assert latte.ingredients == {"kawa": 18, "mleko": 150, "woda": 30}


def test_scaled_keeps_at_least_one_unit():
    assert Recipe({"kawa": 1}).scaled(0.1).ingredients == {"kawa": 1}


@pytest.mark.parametrize("factor", [0, -1, "2", None, True])
def test_scaled_rejects_bad_factor(latte, factor):
    with pytest.raises(InvalidRecipeError):
        latte.scaled(factor)


def test_plus_adds_and_merges_and_keeps_original(latte):
    result = latte.plus({"kawa": 18, "syrop karmelowy": 15})
    assert result.ingredients == {"kawa": 36, "mleko": 150, "woda": 30, "syrop karmelowy": 15}
    assert latte.ingredients["kawa"] == 18