# Symulator-automatu-z-napojami
Projekt wykonany na laboratorium z Zaawansowanego Programowania Obiektowego

## Uruchomienie programu z paczki wydania

Platforma: Python 3.10+ (Windows, Linux, macOS).

```bash
python -m vending
```

## Instalacja i uruchomienie testów

```bash
python -m venv .venv
.venv\Scripts\activate           # Windows
source .venv/bin/activate        # Linux / macOS
pip install -e ".[dev]"
python -m pytest
```

## Warstwa domenowa

##ingredient_stock

Zapas surowców w automacie (kawa, mleko, woda, herbata, matcha, czekolada, syropy).
Ilości są liczbami całkowitymi w jednostkach podstawowych (gramy lub mililitry).
Stan jest prywatny i zmienia się wyłącznie przez metody klasy, które pilnują, żeby
ilość nigdy nie spadła poniżej zera. Nazwy surowców są normalizowane
(`strip().lower()`), więc `" MLEKO "` i `"mleko"` oznaczają to samo.

| Metoda | Działanie |
|---|---|
| `add(name, amount)` | uzupełnia zapas surowca (np. po napełnieniu pojemnika) |
| `quantity(name)` | zwraca aktualną ilość surowca (0, jeśli automat go nie ma) |
| `has_enough(name, amount)` | sprawdza, czy jest co najmniej podana ilość surowca |
| `can_supply(requirements)` | sprawdza, czy zapas wystarczy na wszystkie podane surowce naraz |
| `consume(name, amount)` | zużywa surowiec albo rzuca `InsufficientIngredientsError` |
| `consume_all(requirements)` | zużywa wszystkie surowce albo żadnego: najpierw sprawdza całość, potem odejmuje, więc przy błędzie stan się nie zmienia |
| `levels()` | zwraca kopię aktualnych stanów (do wyświetlenia), zmiana kopii nie psuje zapasu |

Błędne dane (pusta nazwa, ilość niebędąca liczbą całkowitą lub ujemna) powodują
`InvalidIngredientError`. Oba wyjątki dziedziczą po `VendingError`
(`vending/domain/errors.py`).

Metody pomocnicze (prywatne, używane wewnątrz klasy):

| Metoda | Działanie |
|---|---|
| `_clean_name(name)` | sprawdza, że nazwa jest niepustym tekstem, i zwraca ją znormalizowaną (`strip().lower()`); inaczej rzuca `InvalidIngredientError` |
| `_check_amount(amount, minimum)` | sprawdza, że ilość jest liczbą całkowitą (wartość `True`/`False` jest odrzucana) i nie mniejszą niż `minimum`; inaczej rzuca `InvalidIngredientError` |

Obie są metodami statycznymi (`@staticmethod`): nie korzystają ze stanu obiektu (`self`),
tylko sprawdzają podane argumenty. Dzięki nim walidacja jest w jednym miejscu,
a `add`, `consume`, `consume_all` i konstruktor używają tych samych reguł.

## Rejestr użycia LLM

| Plik / fragment | Narzędzie | Do czego użyto i jak zweryfikowano |
|---|---|---|
| .gitignore | Claude | wygenerowany, użyty bez zmian; sprawdzono ignorowanie __pycache__ i .venv |
| pyproject.toml | Claude | wygenerowany, użyty bez zmian; sprawdzono `python -m pip install -e ".[dev]"` i `python -m pytest` |
| vending/__init__.py | Claude | opis |
| vending/domain/errors.py | Claude | wygenerowany, użyty bez zmian; sprawdzono testami |
| tests/test_errors.py | Claude | wygenerowane, użyte bez zmian; pytest: 5 passed |
| vending/domain/ingredient_stock.py | Claude | napisane z wykorzystaniem Claude do pomysłu na metody; sprawdzono testami |
| tests/test_ingredient_stock.py | Claude | wygenerowane; pytest: 34 passed |
| vending/image/__init__.py | Claude | opis |
| vending/image/draw.py | Claude | `draw_machine`, `_row` i `_bar` napisane samodzielnie sprawdzając na bieżąco z Claude; tytuł zmieniony na własny; sprawdzono uruchomieniem i testami |
| tests/test_draw.py | Claude | testy wygenerowane; pytest: 47 passed |
| tests/test_main.py | Claude | testy wygenerowane; pytest: 47 passed |
| .github/workflows/ci.yml | Claude | wygenerowany, użyty bez zmian; plik został najpierw zacommitowany pusty i uzupełniony w kolejnym commicie; sprawdzono zielonym przebiegiem w Actions |
| .github/workflows/release.yml | Claude | wygenerowany, użyty bez zmian |