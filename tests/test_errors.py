import pytest

from vending.domain.errors import (
    InsufficientIngredientsError,
    InvalidIngredientError,
    VendingError,
)


@pytest.mark.parametrize(
    "error",
    [
        InvalidIngredientError("zła nazwa"),
        InsufficientIngredientsError("mleko", 200, 50),
    ],
)
def test_domain_errors_inherit_from_vending_error(error):
    assert isinstance(error, VendingError)


def test_vending_error_catches_derived_errors():
    with pytest.raises(VendingError):
        raise InvalidIngredientError("zła nazwa")


def test_insufficient_ingredients_keeps_details():
    error = InsufficientIngredientsError("mleko", 200, 50)
    assert error.ingredient == "mleko"
    assert error.needed == 200
    assert error.available == 50


def test_insufficient_ingredients_message():
    error = InsufficientIngredientsError("mleko", 200, 50)
    assert str(error) == "Za mało surowca 'mleko': potrzeba 200, dostępne 50."