import random


def ratespiel():
    zahl = random.randint(1, 100)
    tipp = -1
    versuche = 0

    print("Errate meine Zahl zwischen 1 und 100")

    while zahl != tipp:
        tipp = int(input("Dein Tipp: "))
        versuche += 1

        if tipp < zahl:
            print("Zu niedrig geraten")
        elif tipp > zahl:
            print("Zu hoch geraten")

    print(f"Richtig geraten nach {versuche} Versuchen")


if __name__ == '__main__':
    ratespiel()
