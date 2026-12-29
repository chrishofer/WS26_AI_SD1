def geld_verzinsen(betrag: float, zeit: int, prozent: float) -> float:
    erg = betrag
    jahr = 0

    while jahr < zeit:
        erg = erg * (1 + prozent / 100)
        jahr += 1

    return erg


def geld_verzinsen_for(betrag: float, zeit: int, prozent: float) -> float:
    erg = betrag

    for i in range(zeit):
        erg = erg * (1 + prozent / 100)

    return erg


def geld_verzinsen_formel(betrag: float, zeit: int, prozent: float) -> float:
    return betrag * (1 + prozent / 100) ** zeit


if __name__ == '__main__':
    print(geld_verzinsen(1000, 2, 10))
    print(geld_verzinsen_for(1000, 2, 10))
    print(geld_verzinsen_formel(1000, 2, 10))
