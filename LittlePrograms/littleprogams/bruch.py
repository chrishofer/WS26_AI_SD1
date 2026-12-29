class Bruch:
    def __init__(self, zaehler, nenner):
        self.zaehler = zaehler
        self.nenner = nenner

    def __repr__(self):
        return f"{self.zaehler}/{self.nenner}"

    def get_decimal_representation(self):
        return self.zaehler / self.nenner

    def ggt(self):
        # Beim kleineren Wert starten und runterzählen,
        # bis eine Zahl beide ohne Rest teilt
        teiler = min(self.zaehler, self.nenner)
        while self.zaehler % teiler != 0 or self.nenner % teiler != 0:
            teiler = teiler - 1
        return teiler

    def kgv(self, other):
        # Beim größeren Nenner starten und raufzählen,
        # bis eine Zahl durch beide Nenner ohne Rest teilbar ist
        vielfaches = max(self.nenner, other.nenner)
        while vielfaches % self.nenner != 0 or vielfaches % other.nenner != 0:
            vielfaches = vielfaches + 1
        return vielfaches



    def add(self, other):
        # Über Kreuz multiplizieren: a/b + c/d = (a*d + c*b) / (b*d)
        zaehler = self.zaehler * other.nenner + other.zaehler * self.nenner
        nenner = self.nenner * other.nenner
        return Bruch(zaehler, nenner)


    def multiply(self, other):
        return Bruch(self.zaehler * other.zaehler, self.nenner * other.nenner)
