def berechne_einkommenssteuer(einkommen: float, jahr: int) -> float:
    steuersatz4 = 0.40

    if jahr == 2023:
        grenze1 = 11693
        grenze2 = 19134
        grenze3 = 32075
        grenze4 = 62080
        grenze5 = 93120
        steuersatz4 = 0.41
    elif jahr == 2024:
        grenze1 = 12816
        grenze2 = 20818
        grenze3 = 34513
        grenze4 = 66612
        grenze5 = 99266
    elif jahr == 2025:
        grenze1 = 13308
        grenze2 = 21617
        grenze3 = 35836
        grenze4 = 69166
        grenze5 = 103072
    elif jahr == 2026:
        grenze1 = 13539
        grenze2 = 21992
        grenze3 = 36458
        grenze4 = 70365
        grenze5 = 104859
    else:
        return 0

    steuer = 0

    if einkommen > 1000000:
        steuer = steuer + (einkommen - 1000000) * 0.55
        einkommen = 1000000

    if einkommen > grenze5:
        steuer = steuer + (einkommen - grenze5) * 0.50
        einkommen = grenze5

    if einkommen > grenze4:
        steuer = steuer + (einkommen - grenze4) * 0.48
        einkommen = grenze4

    if einkommen > grenze3:
        steuer = steuer + (einkommen - grenze3) * steuersatz4
        einkommen = grenze3

    if einkommen > grenze2:
        steuer = steuer + (einkommen - grenze2) * 0.30
        einkommen = grenze2

    if einkommen > grenze1:
        steuer = steuer + (einkommen - grenze1) * 0.20

    return steuer


if __name__ == '__main__':
    print(berechne_einkommenssteuer(50000, 2023))
    print(berechne_einkommenssteuer(50000, 2024))
    print(berechne_einkommenssteuer(50000, 2025))
    print(berechne_einkommenssteuer(50000, 2026))
    print(berechne_einkommenssteuer(10000, 2026))
    print(berechne_einkommenssteuer(50000, 2022))
