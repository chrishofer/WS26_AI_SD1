def wie_weit_spazieren(gewicht: float, letztes_mal: int, vertraegt_sich: bool) -> float:
    if gewicht < 1:
        if vertraegt_sich:
            return 4
        else:
            return 2
    elif (gewicht > 15 or letztes_mal > 24) and vertraegt_sich:
        return 8
    else:
        return 5


if __name__ == '__main__':
    print(wie_weit_spazieren(0.5, 5, False))  # 2
    print(wie_weit_spazieren(0.5, 5, True))   # 4
    print(wie_weit_spazieren(20, 5, True))    # 8
    print(wie_weit_spazieren(10, 25, True))   # 8
    print(wie_weit_spazieren(10, 5, True))    # 5
    print(wie_weit_spazieren(20, 5, False))   # 5
