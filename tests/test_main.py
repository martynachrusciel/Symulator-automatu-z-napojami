from vending.__main__ import demo, main


def test_demo_stock_contains_basic_ingredients():
    stock = demo()
    for name in ("kawa", "mleko", "woda", "matcha"):
        assert stock.quantity(name) > 0


def test_main_prints_title_and_every_ingredient(capsys):
    main()
    output = capsys.readouterr().out
    assert "AUTOMAT Z NAPOJAMI" in output
    for name in demo().levels():
        assert name in output