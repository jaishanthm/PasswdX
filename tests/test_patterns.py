import unittest
from analyzer.pattern_detector import (
    detect_common_password,
    detect_sequential_pattern,
    detect_repeated_characters,
    detect_keyboard_pattern,
    detect_dictionary_word,
    analyze_patterns
)

class TestPatterns(unittest.TestCase):
    def test_common_password(self):
        self.assertTrue(detect_common_password("password"))
        self.assertTrue(detect_common_password("Password123"))
        self.assertTrue(detect_common_password("admin"))
        self.assertFalse(detect_common_password("StrongP@ssw0rd!"))

    def test_sequential_pattern(self):
        self.assertTrue(detect_sequential_pattern("abc"))
        self.assertTrue(detect_sequential_pattern("1234"))
        self.assertTrue(detect_sequential_pattern("abcdef123"))
        self.assertFalse(detect_sequential_pattern("1357"))

    def test_repeated_characters(self):
        self.assertTrue(detect_repeated_characters("aaaaaaa"))
        self.assertTrue(detect_repeated_characters("1111"))
        self.assertTrue(detect_repeated_characters("P@ss!!!"))
        self.assertFalse(detect_repeated_characters("aabbcc"))

    def test_keyboard_pattern(self):
        self.assertTrue(detect_keyboard_pattern("qwerty123"))
        self.assertTrue(detect_keyboard_pattern("1qaz2wsx"))
        self.assertFalse(detect_keyboard_pattern("randomword"))

    def test_dictionary_word(self):
        self.assertTrue(detect_dictionary_word("football2025"))
        self.assertTrue(detect_dictionary_word("dragon"))
        self.assertFalse(detect_dictionary_word("xyzzy"))

    def test_analyze_patterns(self):
        weaknesses = analyze_patterns("Password123!")
        self.assertIn("Common Password", weaknesses)
        self.assertIn("Sequential Pattern", weaknesses)

if __name__ == '__main__':
    unittest.main()
