def umsatz_aufbereiten(daten: list[tuple[str, float]]) -> dict[str, list[float]]:
    guenstig = [0, 0, 0]
    normal = [0, 0, 0]
    premium = [0, 0, 0]

    for geraet in daten:
        preis = geraet[1]

        if preis < 300:
            guenstig[0] += 1
            guenstig[1] += preis
        elif preis < 600:
            normal[0] += 1
            normal[1] += preis
        else:
            premium[0] += 1
            premium[1] += preis

    if guenstig[0] > 0:
        guenstig[2] = guenstig[1] / guenstig[0]

    if normal[0] > 0:
        normal[2] = normal[1] / normal[0]

    if premium[0] > 0:
        premium[2] = premium[1] / premium[0]

    return {"guenstig": guenstig, "normal": normal, "premium": premium}


def umsatz_aufbereiten_v2(daten: list[tuple[str, float]]) -> dict[str, list[float]]:
    erg = {
        "guenstig": [0, 0, 0],
        "normal": [0, 0, 0],
        "premium": [0, 0, 0]
    }

    for geraet in daten:
        preis = geraet[1]

        if preis < 300:
            kategorie = "guenstig"
        elif preis < 600:
            kategorie = "normal"
        else:
            kategorie = "premium"

        erg[kategorie][0] += 1
        erg[kategorie][1] += preis

    for kategorie in erg:
        if erg[kategorie][0] > 0:
            erg[kategorie][2] = erg[kategorie][1] / erg[kategorie][0]

    return erg


if __name__ == '__main__':
    vd = [("iPhone 18 Pro", 1299), ("Google Pixel 10", 799),
          ("Samsung Galaxy A56", 399), ("Google Pixel 9a", 449),
          ("Xiaomi Redmi Note 14", 199), ("Samsung Galaxy A16", 149)]

    print(umsatz_aufbereiten(vd))
    print(umsatz_aufbereiten_v2(vd))

    print(umsatz_aufbereiten([]))
    print(umsatz_aufbereiten_v2([]))
