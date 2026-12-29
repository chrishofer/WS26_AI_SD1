# Import Statments ganz oben

class Hund: # Namen werden mit CamelCase groß geschrieben (z.B. HundMitKatze)
    # Klassenattribut (oder auch statis. Attribut genannt)
    species = "Canis lupus familiaris"
    zaehler = 0 # zweites Klassenattribut - zählen die Anazahl der Hundeobjekte


    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value >= 0:
            self.__age = value

    # init Methode wird aufgerufen wenn unser neues Objekt/Instanz erzeugt wird
    def __init__(self, n: str, a: int): # für einen neuen Hund bruache ich immer Namen + Alter
        self.name = n # Parameterwert n wird auf Instanzattribut name gespeichert (jedes Hunde Objekt/Instanz hat eigenen Namen)
        self.age = a
        self.__age = a # läuft nicht über property setter
        self.likes_movies = ["Terminator 2", "Scotch and Hutch"]

        Hund.zaehler += 1
        # Hier könnte beliebig weiter komplizierter Code stehen zur Initialisierung
        # oder Datenprüfung, oder andere Methoden oder Funktionen aufrufen, oder Webservice aufrufen

    def __str__(self):
        return f'{self.name} ist schon {self.age} Jahre alt'

    def __repr__(self) -> str:
        return f'Hund(name={self.name}, age={self.age})'

    def __del__(self):
        # Hund.zaehler -= 1 # je nachdem was zuerst aufgelöst wurde
        type(self).zaehler -= 1

    def gib_laut(self, text:str):
        print(f'{self.name} bellt ganz laut {text}')

    # Decotartor bezieht sich immer nur direkt auf Methode/Funktion/Objekt/... direkt darunter
    @classmethod
    def print_anzahl_hunde(cls):
        print(f'Hier gibt es {cls.zaehler} glückliche Hunde')

    @staticmethod
    def test_static():
        print("Statische Methode Test")


if __name__ == '__main__':
    print(Hund.zaehler)
    rex = Hund('Kommissar Rex', 14)
    rex.age = 22
    # rex.__age # es gibt kein __age
    print(rex.age)
    lassie = Hund('Lassie', 10)
    print(Hund.zaehler)
    rex.gib_laut("Hungrig auf Wurstsemmel")

    print(rex)
    print(lassie)

    Hund.print_anzahl_hunde()
    Hund.test_static()
    rex.test_static()
    rex.print_anzahl_hunde()


    hunde_haus = [rex, lassie]
    print(hunde_haus)
    for h in hunde_haus:
        print(h)

    rex = None
    lassie = None
    hunde_haus = None
    h = None

    print(Hund.zaehler)