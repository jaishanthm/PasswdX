import unittest
from analyzer.entropy import (
    calculate_character_set_size,
    calculate_entropy,
    get_entropy_rating,
    calculate_search_space,
    format_search_space
)

class TestEntropy(unittest.TestCase):
    def test_calculate_character_set_size(self):
        val = {"lowercase": True, "uppercase": True, "number": True, "special": True}
        self.assertEqual(calculate_character_set_size("Password123!", val), 94)

        val = {"lowercase": True, "uppercase": False, "number": False, "special": False}
        self.assertEqual(calculate_character_set_size("password", val), 26)

    def test_calculate_entropy(self):
        val = {"lowercase": True, "uppercase": True, "number": True, "special": True}
        entropy = calculate_entropy("Password123!", val)
        self.assertAlmostEqual(entropy, 78.6, delta=0.1)

    def test_get_entropy_rating(self):
        self.assertEqual(get_entropy_rating(25), "Very Weak")
        self.assertEqual(get_entropy_rating(85), "Very Strong")

    def test_calculate_search_space(self):
        val = {"lowercase": True, "uppercase": False, "number": False, "special": False}
        # 26^8
        self.assertEqual(calculate_search_space("password", val), 208827064576)

    def test_format_search_space(self):
        # 475,920,314,814,253,376 is ~475 Quadrillion
        self.assertEqual(format_search_space(475920314814253376), "475 Quadrillion")
        self.assertEqual(format_search_space(100), "100")

if __name__ == '__main__':
    unittest.main()
