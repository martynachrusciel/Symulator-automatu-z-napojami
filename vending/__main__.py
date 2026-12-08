from vending.image.draw import draw_machine
from vending.domain.ingredient_stock import IngredientStock

def demo():
    return IngredientStock(
        {
            "kawa": 500,
            "mleko": 2000,
            "mleko owsiane": 500,
            "mleko sojowe": 200,
            "woda": 5000,
            "herbata czarna": 200,
            "herbata owocowa": 200,
            "matcha": 100,
            "czekolada": 300,
            "syrop karmelowy": 250,
            "syrop waniliowy": 300,
            "syrop piernikowy": 200,
        }
    )

def main():
    print(draw_machine(demo()))


if __name__ == "__main__":
    main()