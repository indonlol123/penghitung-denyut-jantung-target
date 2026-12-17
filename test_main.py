import unittest
from main import zona_jantung
class T(unittest.TestCase):
    def test_zona(self): self.assertEqual(zona_jantung(24),(196,98,167))
if __name__=="__main__": unittest.main()
