# Import Statments ganz oben

class Hund: # Namen werden mit CamelCase groß geschrieben (z.B. HundMitKatze)
    # Klassenattribut (oder auch statis. Attribut genannt)
    species = "Canis lupus familiaris"

    # init Methode wird aufgerufen wenn unser neues Objekt/Instanz erzeugt wird
    def __init__(self, n: str, a: int): # für einen neuen Hund bruache ich immer Namen + Alter
        self.name = n # Parameterwert n wird auf Instanzattribut name gespeichert (jedes Hunde Objekt/Instanz hat eigenen Namen)
        self.age = a
        # Hier könnte beliebig weiter komplizierter Code stehen zur Initialisierung
        # oder Datenprüfung, oder andere Methoden oder Funktionen aufrufen, oder Webservice aufrufen

    def gib_laut(self, text:str):
        print(f'{self.name} bellt ganz laut {text}')


if __name__ == '__main__':
    rex = Hund('Kommissar Rex', 14)
    lassie = Hund('Lassie', 10)
    rex.gib_laut("Hungrig auf Wurstsemmel")

    # Zugriff auf das Klassenattribut
    print(Hund.species)
    print(Hund.__dict__)
    # Zugriff auf dien Instanzattribut
    # print(Hund.age) # Age bezieht sich ja auf einen konkreten Hund
    print(lassie.age)
    print(rex.age)
    # wir können auf das Klassenattribut auch über Instanz/Objekt zugreifen (ACHTUNG: Nur lesend - nicht verändern!!!)
    print(rex.species)
    print(rex.__dict__) # Python schaut im __dict__ der Instanz nach ob es das Attribut rechts vom . gibt
    ## Falls es im Objekt nicht gefunden wird sucht es in der Klasse (Hund) weiter

    # Exkurs: Was würde passieren wenn ich das Klassenattribut über die Instanz ändern wollte (was wir nicht machen sollten)
    rex.species = "Kaetzchen"
    print(rex.species)
    print(Hund.species)
    # wir haben nicht das Klassenattribut geändern sondern dem Hund rex ein neues Instanzattribut hinzufgefügt
    print(rex.__dict__) # wir sehen hier ein drittes Attribut
    # Exkurs Ende: Sollen wir nicht machen ENDE

    # Klassenattribut ändern
    Hund.species = "Test"
    print(Hund.species)


    #print(rex)
