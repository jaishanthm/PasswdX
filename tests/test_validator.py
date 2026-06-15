import unittest
from analyzer.validator import validate_password

class TestValidator(unittest.TestCase):
    def test_validate_password_weak(self):
        result = validate_password("password")
        self.assertTrue(result["length"])
        self.assertFalse(result["uppercase"])
        self.assertTrue(result["lowercase"])
        self.assertFalse(result["number"])
        self.assertFalse(result["special"])

    def test_validate_password_strong(self):
        result = validate_password("Password123!")
        self.assertTrue(result["length"])
        self.assertTrue(result["uppercase"])
        self.assertTrue(result["lowercase"])
        self.assertTrue(result["number"])
        self.assertTrue(result["special"])

    def test_validate_password_short(self):
        result = validate_password("P@ss")
        self.assertFalse(result["length"])
        self.assertTrue(result["uppercase"])
        self.assertTrue(result["lowercase"])
        self.assertFalse(result["number"])
        self.assertTrue(result["special"])

if __name__ == '__main__':
    unittest.main()
