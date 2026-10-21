import unittest

from src.converter import Converter


class TestConverter(unittest.TestCase):

    # x ∈ [100.7; +∞) -> 1000
    def test_granica_100_7_vozvrashchaet_1000(self):
        self.assertEqual(Converter.do(100.7), 1000)

    def test_bolshoe_chislo_vozvrashchaet_1000(self):
        self.assertEqual(Converter.do(250.3), 1000)

    # x ∈ (0; 100.7) -> int(x)
    def test_granica_100_6_vozvrashchaet_celuyu_chast(self):
        self.assertEqual(Converter.do(100.6), 100)

    def test_polozhitelnoe_chislo_vozvrashchaet_celuyu_chast(self):
        self.assertEqual(Converter.do(65.7), 65)

    def test_granica_0_1_vozvrashchaet_0(self):
        self.assertEqual(Converter.do(0.1), 0)

    # x == 0.0 -> ValueError
    def test_nol_vyzyvaet_value_error(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)

    # x ∈ [-30.4; 0) -> int(x) - 5
    def test_granica_minus_0_1_vozvrashchaet_minus_5(self):
        self.assertEqual(Converter.do(-0.1), -5)

    def test_otricatelnoe_chislo_vozvrashchaet_celuyu_chast_minus_5(self):
        self.assertEqual(Converter.do(-15.8), -20)

    def test_granica_minus_30_4_vozvrashchaet_minus_35(self):
        self.assertEqual(Converter.do(-30.4), -35)

    # x ∈ (-∞; -30.5] -> -2000
    def test_granica_minus_30_5_vozvrashchaet_minus_2000(self):
        self.assertEqual(Converter.do(-30.5), -2000)

    def test_bolshoe_otricatelnoe_chislo_vozvrashchaet_minus_2000(self):
        self.assertEqual(Converter.do(-94.5), -2000)

    # Тип результата — int
    def test_rezultat_imeet_tip_int(self):
        self.assertIsInstance(Converter.do(65.7), int)


if __name__ == "__main__":
    unittest.main()
