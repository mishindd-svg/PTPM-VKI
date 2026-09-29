import unittest

from src.delivery import calculate_delivery_cost


class TestDostavka(unittest.TestCase):

    def test_ves_menshe_minimuma(self):
        result = calculate_delivery_cost(
            0.09,
            100,
            "обычный"
        )
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_ves_ravno_minimumu(self):
        result = calculate_delivery_cost(
            0.1,
            100,
            "обычный"
        )
        self.assertEqual(result, (700, "2026-09-04"))

    def test_ves_bolshe_maksimuma(self):
        result = calculate_delivery_cost(
            50.1,
            100,
            "обычный"
        )
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_distanciya_menshe_minimuma(self):
        result = calculate_delivery_cost(
            1,
            0,
            "обычный"
        )
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_distanciya_bolshe_maksimuma(self):
        result = calculate_delivery_cost(
            1,
            5001,
            "обычный"
        )
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_nepravilnyi_tip_posylki(self):
        result = calculate_delivery_cost(
            1,
            100,
            "нестандартный"
        )
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_obychnaya_dostavka(self):
        result = calculate_delivery_cost(
            1,
            100,
            "обычный"
        )
        self.assertEqual(result, (700, "2026-09-04"))

    def test_hrupkaya_dostavka(self):
        result = calculate_delivery_cost(
            1,
            100,
            "хрупкий"
        )
        self.assertEqual(result, (1000, "2026-09-04"))

    def test_opasnaya_dostavka(self):
        result = calculate_delivery_cost(
            1,
            100,
            "опасный"
        )
        self.assertEqual(result, (1700, "2026-09-04"))

    def test_ves_ot_pyati_do_dvadcati(self):
        result = calculate_delivery_cost(
            10,
            100,
            "обычный"
        )
        self.assertEqual(result, (840, "2026-09-04"))

    def test_ves_ot_dvadcati(self):
        result = calculate_delivery_cost(
            20,
            100,
            "обычный"
        )
        self.assertEqual(result, (1050, "2026-09-04"))

    def test_srochnaya_dostavka(self):
        result = calculate_delivery_cost(
            1,
            1000,
            "обычный",
            True
        )
        self.assertEqual(result, (2600, "2026-09-04"))

    def test_dalnyaya_dostavka(self):
        result = calculate_delivery_cost(
            1,
            1500,
            "обычный"
        )
        self.assertEqual(result, (7700, "2026-09-06"))

    def test_srochnaya_dostavka_na_malenkoe_rasstoyanie(self):
        result = calculate_delivery_cost(
            1,
            100,
            "обычный",
            True
        )
        self.assertEqual(result, (350, "2026-09-03"))

    def test_srochnaya_opasnaya_dostavka(self):
        result = calculate_delivery_cost(
            1,
            1000,
            "опасный",
            True
        )
        self.assertEqual(result, (3100, "2026-09-04"))

    def test_ves_ravno_pyati(self):
        result = calculate_delivery_cost(
            5,
            100,
            "обычный"
        )
        self.assertEqual(result, (700, "2026-09-04"))

    def test_ves_bolshe_pyati(self):
        result = calculate_delivery_cost(
            5.1,
            100,
            "обычный"
        )
        self.assertEqual(result, (840, "2026-09-04"))

    def test_ves_ravno_pyatidesyati(self):
        result = calculate_delivery_cost(
            50,
            100,
            "обычный"
        )
        self.assertEqual(result, (1050, "2026-09-04"))

    def test_distanciya_ravno_pyatisot(self):
        result = calculate_delivery_cost(
            1,
            500,
            "обычный"
        )
        self.assertEqual(result, (2700, "2026-09-04"))

    def test_distanciya_bolshe_pyatisot(self):
        result = calculate_delivery_cost(
            1,
            501,
            "обычный"
        )
        self.assertEqual(result, (2705, "2026-09-04"))

    def test_distanciya_ravno_pyatitysyacham(self):
        result = calculate_delivery_cost(
            1,
            5000,
            "обычный"
        )
        self.assertEqual(result, (25200, "2026-09-13"))

    def test_srochnaya_dostavka_menshe_pyatisot(self):
        result = calculate_delivery_cost(
            1,
            100,
            "обычный",
            True
        )
        self.assertEqual(result, (350, "2026-09-03"))


if __name__ == "__main__":
    unittest.main()
