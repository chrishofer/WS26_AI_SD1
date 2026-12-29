import unittest
from littleprogams.bruch import Bruch

class TestBruch(unittest.TestCase):


    def setUp(self):
        # Wird vor JEDEM Test neu ausgeführt
        self.einhalb = Bruch(1, 2)
        self.eindrittel = Bruch(1, 3)
        self.zweidrittel = Bruch(2, 3)
        self.einviertel = Bruch(1, 4)
        self.dreiviertel = Bruch(3, 4)
        self.einsechstel = Bruch(1, 6)
        self.sechsachtel = Bruch(6, 8)

    def test_repr(self):
        output = repr(self.zweidrittel) # exercise (zu testendes System ausführen)
        self.assertEqual(output, "2/3") # verify


    def test_dezimal(self):
        erg = self.einviertel.get_decimal_representation() # Ausführen der zu testenden Methode
        self.assertEqual(erg, 0.25) # Überprüfen ob tatsächliches ERgebnis dem erwarteten Ergebnis entesprich
        self.assertAlmostEqual(self.zweidrittel.get_decimal_representation(), 0.6666, places=3)

    def test_add(self):
        ergebnis = self.einhalb.add(self.eindrittel)
        self.assertEqual(ergebnis.zaehler, 5)
        self.assertEqual(ergebnis.nenner, 6)

    def test_add_gleicher_nenner(self):
        ergebnis = self.einviertel.add(self.einviertel)
        self.assertEqual(ergebnis.zaehler, 8)
        self.assertEqual(ergebnis.nenner, 16)

    def test_multiply(self):
        ergebnis = self.zweidrittel.multiply(self.dreiviertel)
        self.assertEqual(ergebnis.zaehler, 6)
        self.assertEqual(ergebnis.nenner, 12)

    def test_ggt(self):
        self.assertEqual(self.sechsachtel.ggt(), 2)
        self.assertEqual(self.zweidrittel.ggt(), 1)

    def test_kgv(self):
        self.assertEqual(self.einviertel.kgv(self.einsechstel), 12)
        self.assertEqual(self.eindrittel.kgv(self.einhalb), 6)


if __name__ == "__main__":
    unittest.main()