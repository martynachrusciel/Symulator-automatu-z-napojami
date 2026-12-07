import pytest

from vending.domain.errors import InsufficientIngredientsError, InvalidIngredientError
from vending.domain.ingredient_stock import IngredientStock


@pytest.fixture
def stock():
    return IngredientStock({"kawa": 500, "mleko": 1000, "woda": 2000})


def test_empty_stock_has_nothing():
    empty = IngredientStock()
    assert empty.levels() == {}
    assert empty.quantity("kawa") == 0


def test_initial_amounts_and_name_normalization(stock):
    assert stock.quantity("kawa") == 500
    assert stock.quantity("  MLEKO ") == 1000


def test_initial_zero_amount_is_allowed():
    assert IngredientStock({"kawa": 0}).quantity("kawa") == 0


@pytest.mark.parametrize("name", ["", "   ", None, 5])
def test_rejects_invalid_name(name):
    with pytest.raises(InvalidIngredientError):
        IngredientStock({name: 10})


@pytest.mark.parametrize("amount", [-1, 2.5, "10", None, True])
def test_rejects_invalid_initial_amount(amount):
    with pytest.raises(InvalidIngredientError):
        IngredientStock({"kawa": amount})


def test_add_increases_quantity(stock):
    stock.add("kawa", 100)
    stock.add("syrop waniliowy", 50)
    assert stock.quantity("kawa") == 600
    assert stock.quantity("syrop waniliowy") == 50


@pytest.mark.parametrize("amount", [0, -5, 1.5, True])
def test_add_rejects_invalid_amount(stock, amount):
    with pytest.raises(InvalidIngredientError):
        stock.add("kawa", amount)
    assert stock.quantity("kawa") == 500


def test_consume_decreases_quantity(stock):
    stock.consume("mleko", 200)
    assert stock.quantity("mleko") == 800


def test_consume_exact_remaining_amount(stock):
    stock.consume("kawa", 500)
    assert stock.quantity("kawa") == 0


def test_consume_too_much_raises_with_details_and_keeps_state(stock):
    with pytest.raises(InsufficientIngredientsError) as info:
        stock.consume("kawa", 501)
    assert info.value.ingredient == "kawa"
    assert info.value.needed == 501
    assert info.value.available == 500
    assert stock.quantity("kawa") == 500


def test_consume_unknown_ingredient_raises(stock):
    with pytest.raises(InsufficientIngredientsError) as info:
        stock.consume("matcha", 10)
    assert info.value.available == 0


@pytest.mark.parametrize("amount", [0, -1, 2.5])
def test_consume_rejects_invalid_amount(stock, amount):
    with pytest.raises(InvalidIngredientError):
        stock.consume("kawa", amount)


def test_has_enough_and_can_supply(stock):
    assert stock.has_enough("kawa", 500)
    assert not stock.has_enough("kawa", 501)
    assert stock.can_supply({"kawa": 18, "mleko": 150})
    assert not stock.can_supply({"kawa": 18, "matcha": 2})


def test_consume_all_uses_every_ingredient(stock):
    stock.consume_all({"kawa": 18, "mleko": 150})
    assert stock.quantity("kawa") == 482
    assert stock.quantity("mleko") == 850


def test_consume_all_is_all_or_nothing(stock):
    with pytest.raises(InsufficientIngredientsError):
        stock.consume_all({"kawa": 18, "matcha": 2})
    assert stock.quantity("kawa") == 500  # kawa nie została częściowo zużyta


def test_consume_all_sums_duplicate_names_after_normalization(stock):
    with pytest.raises(InsufficientIngredientsError):
        stock.consume_all({"kawa": 300, " KAWA ": 300})
    assert stock.quantity("kawa") == 500


def test_levels_returns_a_copy(stock):
    levels = stock.levels()
    levels["kawa"] = 0
    assert stock.quantity("kawa") == 500