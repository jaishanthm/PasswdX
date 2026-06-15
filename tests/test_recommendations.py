import unittest
from analyzer.recommendation_engine import (
    generate_recommendations,
    estimate_improved_score,
    get_security_tip
)

class TestRecommendations(unittest.TestCase):
    def test_generate_recommendations(self):
        validation = {
            "length": True,
            "uppercase": True,
            "lowercase": True,
            "number": True,
            "special": False
        }
        weaknesses = ["Common Password", "Sequential Pattern"]
        recs = generate_recommendations(validation, weaknesses, 55.0)
        
        self.assertIn("Add special characters", recs)
        self.assertIn("Avoid common passwords", recs)
        self.assertIn("Remove predictable sequences", recs)
        self.assertIn("Increase length to 16+ characters for significantly higher entropy", recs)
        self.assertEqual(len(recs), 4)

    def test_estimate_improved_score(self):
        score = estimate_improved_score(55, {}, [])
        self.assertGreaterEqual(score, 55)
        self.assertEqual(score, 100) # Since we made it return 100 for a perfect fix

    def test_get_security_tip(self):
        tip = get_security_tip()
        self.assertTrue(isinstance(tip, str))
        self.assertGreater(len(tip), 0)

if __name__ == '__main__':
    unittest.main()
