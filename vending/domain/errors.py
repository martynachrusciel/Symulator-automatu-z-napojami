"""Własne wyjątki projektu.

Wszystkie dziedziczą po VendingError. Dzięki temu kod, który obsługuje
automat (np. interfejs konsolowy), może jednym blokiem `except VendingError`
złapać każdy błąd domenowy i pokazać użytkownikowi komunikat, a przypadkowe
błędy programistyczne (np. TypeError) nadal wychodzą na wierzch.
"""


class VendingError(Exception):
    """Bazowy wyjątek wszystkich błędów automatu."""


class InvalidIngredientError(VendingError):
    """Niepoprawne dane surowca, np. pusta nazwa albo ujemna ilość."""


class InsufficientIngredientsError(VendingError):
    """W automacie jest za mało surowca, żeby przygotować napój."""

    def __init__(self, ingredient: str, needed: int, available: int) -> None:
        self.ingredient = ingredient
        self.needed = needed
        self.available = available
        super().__init__(
            f"Za mało surowca '{ingredient}': potrzeba {needed}, dostępne {available}."
        )
class InvalidRecipeError(VendingError):
    """Niepoprawny przepis: pusty albo zły mnożnik."""