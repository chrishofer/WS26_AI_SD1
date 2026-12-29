import random


def wie_oft_wuerfeln(seite: int, anzahl: int) -> int:
    versuche = 0
    treffer = 0

    while treffer < anzahl:
        zahl = random.randint(1, 6)
        versuche += 1

        if zahl == seite:
            treffer += 1

    return versuche


if __name__ == '__main__':
    print(wie_oft_wuerfeln(3, 100))

    for seite in range(1, 7):
        print(seite, wie_oft_wuerfeln(seite, 10))

    for seite in range(1, 7):
        print(seite, wie_oft_wuerfeln(seite, 10000))
