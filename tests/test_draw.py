import pytest

from vending.domain.ingredient_stock import IngredientStock
from vending.image.draw import BAR_SLOTS, _bar, draw_machine


@pytest.fixture
def stock():
    return IngredientStock({"kawa": 500, "mleko": 2000, "matcha": 100})


@pytest.mark.parametrize(
    "amount, filled",
    [(0, 0), (99, 0), (100, 1), (300, 3), (1000, 10), (5000, 10)],
)
def test_bar_fills_one_slot_per_100_up_to_limit(amount, filled):
    bar = _bar(amount)
    assert len(bar) == BAR_SLOTS
    assert bar == "#" * filled + "." * (BAR_SLOTS - filled)


def test_draw_machine_contains_every_ingredient(stock):
    text = draw_machine(stock)
    for name in stock.levels():
        assert name in text


def test_draw_machine_shows_amounts(stock):
    text = draw_machine(stock)
    assert "500" in text
    assert "2000" in text


def test_draw_machine_all_lines_have_equal_length(stock):
    lines = draw_machine(stock).splitlines()
    assert len({len(line) for line in lines}) == 1


def test_draw_machine_works_for_empty_stock():
    lines = draw_machine(IngredientStock()).splitlines()
    assert len(lines) > 0
    assert len({len(line) for line in lines}) == 1


def test_draw_machine_does_not_change_stock(stock):
    before = stock.levels()
    draw_machine(stock)
    assert stock.levels() == before