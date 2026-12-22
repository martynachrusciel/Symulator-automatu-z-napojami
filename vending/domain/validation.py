from vending.domain.errors import InvalidIngredientError


def clean_name(name):
    """Sprawdza nazwę surowca i zwraca ją znormalizowaną (bez spacji, małymi literami)."""
    if not isinstance(name, str) or not name.strip():
        raise InvalidIngredientError("Nazwa surowca nie może być pusta.")
    return name.strip().lower()


def check_amount(amount, minimum):
    """Sprawdza, że ilość jest liczbą całkowitą nie mniejszą niż minimum."""
    if isinstance(amount, bool) or not isinstance(amount, int):
        raise InvalidIngredientError("Ilość surowca musi być liczbą całkowitą.")
    if amount < minimum:
        raise InvalidIngredientError(f"Ilość surowca musi wynosić co najmniej {minimum}.")