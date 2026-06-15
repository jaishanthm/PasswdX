import unittest
from analyzer.scorer import calculate_score, get_strength

class TestScorer(unittest.TestCase):
    def test_calculate_score(self):
        validation = {
            "length": True,
            "uppercase": True,
            "lowercase": True,
            "number": True,
            "special": True
        }
        self.assertEqual(calculate_score(validation), 100)
        
        validation["special"] = False
        self.assertEqual(calculate_score(validation), 80)

    def test_calculate_score_with_penalties(self):
        validation = {
            "length": True,
            "uppercase": True,
            "lowercase": True,
            "number": True,
            "special": True
        }
        weaknesses = ["Common Password", "Sequential Pattern"]
        # Score is 100 - 40 - 20 = 40
        self.assertEqual(calculate_score(validation, weaknesses), 40)
        
        weaknesses = ["Common Password", "Sequential Pattern", "Repeated Characters", "Keyboard Pattern", "Dictionary Word"]
        # Score should floor at 0
        self.assertEqual(calculate_score(validation, weaknesses), 0)

    def test_get_strength(self):
        self.assertEqual(get_strength(20), "Very Weak")
        self.assertEqual(get_strength(40), "Weak")
        self.assertEqual(get_strength(60), "Moderate")
        self.assertEqual(get_strength(80), "Strong")
        self.assertEqual(get_strength(100), "Very Strong")

if __name__ == '__main__':
    unittest.main()
