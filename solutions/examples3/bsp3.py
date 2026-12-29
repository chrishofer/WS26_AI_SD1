def fehlerhafte_daten_aufbereiten(daten: list[tuple[str, float]]) -> list[list]:
    """Findet fehlerhafte Produkte und liefert Name, Position und geschätzten Preis.

    Parameters
    ----------
    daten : list of tuple of str, float
        Verkaufsdaten mit Gerätenamen und Preisen.
        Fehlerhafte Preise sind -1 oder None.

    Returns
    -------
    list of list
        Gerätename, Index und durchschnittlicher Preis.
        Falls kein Vergleichspreis existiert, wird -1 verwendet.
    """
    erg = []

    for i in range(len(daten)):
        name = daten[i][0]
        preis = daten[i][1]

        if preis == -1 or preis is None:
            summe = 0
            anzahl = 0

            for geraet in daten:
                if geraet[0] == name:
                    if geraet[1] != -1 and geraet[1] is not None:
                        summe += geraet[1]
                        anzahl += 1

            if anzahl > 0:
                durchschnitt = summe / anzahl
            else:
                durchschnitt = -1

            erg.append([name, i, durchschnitt])

    return erg


def fehlerhafte_daten_aufbereiten_v2(daten: list[tuple[str, float]]) -> list[list]:
    inkorrekte_idx = []
    preise = {}

    for i in range(len(daten)):
        name = daten[i][0]
        preis = daten[i][1]

        if preis == -1 or preis is None:
            inkorrekte_idx.append(i)
        else:
            if name not in preise:
                preise[name] = [0, 0]

            preise[name][0] += preis
            preise[name][1] += 1

    erg = []

    for i in inkorrekte_idx:
        name = daten[i][0]

        if name in preise:
            durchschnitt = preise[name][0] / preise[name][1]
        else:
            durchschnitt = -1

        erg.append([name, i, durchschnitt])

    return erg


if __name__ == '__main__':
    vd = [("iPhone 18 Pro", 1299),
          ("Google Pixel 10", 799),
          ("iPhone 18 Pro", None),
          ("Samsung Galaxy A56", -1),
          ("iPhone 18 Pro", 1199),
          ("Google Pixel 10", 699),
          ("Google Pixel 10", -1),
          ("iPhone 18 Pro", -1)]

    print(fehlerhafte_daten_aufbereiten(vd))
    print(fehlerhafte_daten_aufbereiten_v2(vd))
