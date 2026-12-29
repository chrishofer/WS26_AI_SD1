def naechste_zecken_impfung(alter: int, letztes_impfungs_jahr: int, erste_auffrischung: bool) -> int:
    if alter >= 60 or erste_auffrischung:
        return letztes_impfungs_jahr + 3
    else:
        return letztes_impfungs_jahr + 5


if __name__ == '__main__':
    print(naechste_zecken_impfung(30, 2025, True))   # 2028
    print(naechste_zecken_impfung(30, 2025, False))  # 2030
    print(naechste_zecken_impfung(60, 2025, False))  # 2028
    print(naechste_zecken_impfung(65, 2025, True))   # 2028
