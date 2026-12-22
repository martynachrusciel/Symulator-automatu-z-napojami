from vending.domain.errors import InvalidRecipeError
from vending.domain.validation import check_amount, clean_name


class Recipe:
    """Przepis: ile jakiego surowca potrzeba na jedną porcję napoju.

    Obiekt jest niezmienny: scaled() i plus() zwracają NOWY przepis.
    """

    def __init__(self, ingredients):
        if not ingredients:                                   # słownik jest pusty
            raise InvalidRecipeError("Przepis musi zawierać co najmniej jeden surowiec.")
        cleaned = {}
        for name, amount in ingredients.items():
            key = clean_name(name)                           
            check_amount(amount, minimum=1)                              
            cleaned[key] = cleaned.get(key, 0) + amount
        self._ingredients = cleaned

    @property
    def ingredients(self):
        return dict(self._ingredients)                                

    def scaled(self, factor):
        if isinstance(factor, bool) or not isinstance(factor, (int, float)) or factor <= 0:
            raise InvalidRecipeError("Mnożnik przepisu musi być liczbą większą od zera.")
        return Recipe({name: max(1, round(amount * factor)) for name, amount in self._ingredients.items()})

    def plus(self, extra):
        combined = dict(self._ingredients)
        for name, amount in extra.items():
            key = clean_name(name)  
            check_amount(amount, minimum=1)                              
            combined[key] = combined.get(key, 0) + amount                                 
        return Recipe(combined)