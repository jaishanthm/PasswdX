import unittest
from analyzer.hashing import calculate_sha256, demonstrate_avalanche

class TestHashing(unittest.TestCase):
    def test_calculate_sha256(self):
        hash_val = calculate_sha256("password")
        # SHA-256 of "password"
        self.assertEqual(hash_val, "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8")

    def test_demonstrate_avalanche(self):
        altered, hash1, hash2 = demonstrate_avalanche("Password123!")
        self.assertNotEqual(hash1, hash2)
        self.assertEqual(altered, "Password123?")

if __name__ == '__main__':
    unittest.main()
