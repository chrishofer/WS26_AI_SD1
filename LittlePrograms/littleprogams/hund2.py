# Import Statments ganz oben

class Hund: # Namen werden mit CamelCase groß geschrieben (z.B. HundMitKatze)
    # Klassenattribut (oder auch statis. Attribut genannt)
    species = "Canis lupus familiaris"

    # init Methode wird aufgerufen wenn unser neues Objekt/Instanz erzeugt wird
    def __init__(self, n: str, a: int): # für einen neuen Hund bruache ich immer Namen + Alter
        self.name = n # Parameterwert n wird auf Instanzattribut name gespeichert (jedes Hunde Objekt/Instanz hat eigenen Namen)
        self.age = a
        self.likes_movies = ["Terminator 2", "Scotch and Hutch"]
        # Hier könnte beliebig weiter komplizierter Code stehen zur Initialisierung
        # oder Datenprüfung, oder andere Methoden oder Funktionen aufrufen, oder Webservice aufrufen

    def __str__(self):
        return f'{self.name} ist schon {self.age} Jahre alt'

    def __repr__(self) -> str:
        return f'Hund(name={self.name}, age={self.age})'

    def gib_laut(self, text:str):
        print(f'{self.name} bellt ganz laut {text}')




if __name__ == '__main__':
    rex = Hund('Kommissar Rex', 14)
    lassie = Hund('Lassie', 10)
    rex.gib_laut("Hungrig auf Wurstsemmel")

    print(rex)
    print(lassie)