from collections.abc import Mapping

from vending.domain.errors import InsufficientIngredientsError, InvalidIngredientError


class IngredientStock:
    """Zapas surowców w automacie (kawa, mleko, woda, syropy...).

    Ilości są liczbami całkowitymi w g albo ml. Stan jest prywatny: z zewnątrz zmienia się go wyłącznie 
    przez add(), consume() i consume_all(), które pilnują, żeby ilość nigdy nie spadła poniżej zera.
    """

    def __init__(self, initial: Mapping[str, int] | None = None) -> None: 
        """Konstruktor"""
        self._amounts: dict[str, int] = {}
        for name, amount in (initial or {}).items():
            key = self._clean_name(name)
            self._check_amount(amount, minimum=0)
            self._amounts[key] = self._amounts.get(key, 0) + amount

    @staticmethod
    def _clean_name(name: str) -> str:
        if not isinstance(name, str) or not name.strip():
            raise InvalidIngredientError("Nazwa surowca nie może być pusta.")
        return name.strip().lower()

    @staticmethod
    def _check_amount(amount: int, minimum: int) -> None:
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise InvalidIngredientError("Ilość surowca musi być liczbą całkowitą.")
        if amount < minimum:
            raise InvalidIngredientError(
                f"Ilość surowca musi wynosić co najmniej {minimum}."
            )

    def add(self, name: str, amount: int) -> None:
        """Uzupełnia zapas surowca (np. po napełnieniu pojemnika)."""
        key = self._clean_name(name)
        self._check_amount(amount, minimum=1)
        self._amounts[key] = self._amounts.get(key, 0) + amount

    def quantity(self, name: str) -> int:
        """Aktualna ilość surowca (0, jeśli automat go nie ma)."""
        return self._amounts.get(self._clean_name(name), 0)

    def has_enough(self, name: str, amount: int) -> bool:
        self._check_amount(amount, minimum=1)
        return self.quantity(name) >= amount

    def can_supply(self, requirements: Mapping[str, int]) -> bool:
        """Czy zapas wystarczy na wszystkie podane surowce naraz."""
        return all(self.has_enough(name, amount) for name, amount in requirements.items())

    def consume(self, name: str, amount: int) -> None:
        """Zużywa surowiec albo rzuca InsufficientIngredientsError."""
        key = self._clean_name(name)
        self._check_amount(amount, minimum=1)
        available = self._amounts.get(key, 0)
        if available < amount:
            raise InsufficientIngredientsError(key, amount, available)
        self._amounts[key] = available - amount

    def consume_all(self, requirements: Mapping[str, int]) -> None:
        """Zużywa wszystkie surowce albo żadnego (bez częściowego zużycia).

        Najpierw sprawdza wszystko, dopiero potem odejmuje, więc przy braku
        któregokolwiek surowca stan zapasu pozostaje bez zmian.
        """
        needed: dict[str, int] = {}
        for name, amount in requirements.items():
            key = self._clean_name(name)
            self._check_amount(amount, minimum=1)
            needed[key] = needed.get(key, 0) + amount
        for key, amount in needed.items():
            available = self._amounts.get(key, 0)
            if available < amount:
                raise InsufficientIngredientsError(key, amount, available)
        for key, amount in needed.items():
            self._amounts[key] -= amount

    def levels(self) -> dict[str, int]:
        """Kopia aktualnych stanów (do wyświetlenia); zmiana kopii nic nie psuje."""
        return dict(self._amounts)