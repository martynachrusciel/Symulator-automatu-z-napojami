from collections.abc import Mapping
from vending.domain.validation import check_amount, clean_name
from vending.domain.errors import InsufficientIngredientsError


class IngredientStock:
    """Zapas surowców w automacie (kawa, mleko, woda, syropy...).

    Ilości są liczbami całkowitymi w g albo ml. Stan jest prywatny: z zewnątrz zmienia się go wyłącznie 
    przez add(), consume() i consume_all(), które pilnują, żeby ilość nigdy nie spadła poniżej zera.
    """

    def __init__(self, initial: Mapping[str, int] | None = None) -> None: 
        """Konstruktor"""
        self._amounts: dict[str, int] = {}
        for name, amount in (initial or {}).items():
            key = clean_name(name)
            check_amount(amount, minimum=0)
            self._amounts[key] = self._amounts.get(key, 0) + amount


    def add(self, name: str, amount: int) -> None:
        """Uzupełnia zapas surowca (np. po napełnieniu pojemnika)."""
        key = clean_name(name)
        check_amount(amount, minimum=1)
        self._amounts[key] = self._amounts.get(key, 0) + amount

    def quantity(self, name: str) -> int:
        """Aktualna ilość surowca (0, jeśli automat go nie ma)."""
        return self._amounts.get(clean_name(name), 0)

    def has_enough(self, name: str, amount: int) -> bool:
        check_amount(amount, minimum=1)
        return self.quantity(name) >= amount

    def can_supply(self, requirements: Mapping[str, int]) -> bool:
        """Czy zapas wystarczy na wszystkie podane surowce naraz."""
        return all(self.has_enough(name, amount) for name, amount in requirements.items())

    def consume(self, name: str, amount: int) -> None:
        """Zużywa surowiec albo rzuca InsufficientIngredientsError."""
        key = clean_name(name)
        check_amount(amount, minimum=1)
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
            key = clean_name(name)
            check_amount(amount, minimum=1)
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