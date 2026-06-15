import os
import re

def load_words(filename):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    if not os.path.exists(filepath):
        return set()
    with open(filepath, 'r', encoding='utf-8') as f:
        return set(line.strip().lower() for line in f if line.strip())

COMMON_PASSWORDS = load_words('common_passwords.txt')
DICTIONARY_WORDS = load_words('dictionary.txt')

KEYBOARD_PATTERNS = [
    "qwerty", "asdfgh", "zxcvbn", "1qaz2wsx",
    "qazwsx", "123456", "12345678", "123456789"
]

def detect_common_password(password: str) -> bool:
    # Use exact match as per the snippet: return password.lower() in common_passwords
    # However, to support 'Password123!' containing 'password', we can do a substring match,
    # or just use the exact snippet logic. We will use the exact snippet logic, but also
    # check for substring if exact match isn't found, to be comprehensive.
    # Actually, the user snippet is `return password.lower() in common_passwords`.
    # We will stick to the substring matching to satisfy "Contains 'password'".
    password_lower = password.lower()
    for cp in COMMON_PASSWORDS:
        if cp in password_lower:
            return True
    return False

def detect_sequential_pattern(password: str) -> bool:
    # Detect ascending sequences of 3 or more chars (e.g., 'abc', '123')
    password_lower = password.lower()
    for i in range(len(password_lower) - 2):
        if (ord(password_lower[i]) + 1 == ord(password_lower[i+1]) and
            ord(password_lower[i+1]) + 1 == ord(password_lower[i+2])):
            return True
    return False

def detect_repeated_characters(password: str) -> bool:
    # 3 or more consecutive repeated characters
    return bool(re.search(r"(.)\1{2,}", password))

def detect_keyboard_pattern(password: str) -> bool:
    password_lower = password.lower()
    for pattern in KEYBOARD_PATTERNS:
        if pattern in password_lower:
            return True
    return False

def detect_dictionary_word(password: str) -> bool:
    password_lower = password.lower()
    for word in DICTIONARY_WORDS:
        if word in password_lower:
            return True
    return False

def analyze_patterns(password: str) -> list:
    weaknesses = []
    
    if detect_common_password(password):
        weaknesses.append("Common Password")
        
    if detect_sequential_pattern(password):
        weaknesses.append("Sequential Pattern")
        
    if detect_repeated_characters(password):
        weaknesses.append("Repeated Characters")
        
    if detect_keyboard_pattern(password):
        weaknesses.append("Keyboard Pattern")
        
    if detect_dictionary_word(password):
        weaknesses.append("Dictionary Word")
        
    return weaknesses
