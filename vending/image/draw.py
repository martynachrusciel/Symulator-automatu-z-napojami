WIDTH = 38        # szerokość wnętrza ramki (między znakami |)
BAR_SLOTS = 10    # ile pól ma pasek poziomu


def _row(text):
    return "|" + text.ljust(WIDTH) + "|"


def _bar(amount):
    filled = min(amount // 100, BAR_SLOTS)
    return "#" * filled + "." * (BAR_SLOTS - filled)

def draw_machine(stock):
    top = "+" + "=" * WIDTH + "+"
    separator = "+" + "-" * WIDTH + "+"
    lines = [top, _row("AUTOMAT Z NAPOJAMI".center(WIDTH)), separator]
    for name, amount in sorted(stock.levels().items()):
        lines.append(_row(f"  {name:<18}{amount:>5}  {_bar(amount)}"))

    lines.append(separator)
    lines.append(_row("[ wydawanie ]".center(WIDTH)))
    lines.append(top)

    return "\n".join(lines)