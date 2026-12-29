def reihe():
    erg = 0
    z = 2

    while z <= 100:
        erg += 1 / z
        z += 1

    print(erg)


def reihe_for():
    erg = 0

    for z in range(2, 101):
        erg += 1 / z

    print(erg)


if __name__ == '__main__':
    reihe()
    reihe_for()
