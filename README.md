<p align="center">
  <img src="logo.png" alt="PasswdX Logo" width="300" />
</p>

# PasswdX
> An Educational & Cryptographic Password Strength Analyzer

PasswdX goes beyond simple complexity rules. It introduces real cybersecurity concepts to help users understand *why* a password is secure, teaching them about entropy, search space mathematics, and cryptographic hashing along the way.

## Features

- **Complexity Validation**: Checks length, uppercase, lowercase, numbers, and symbols.
- **Human-Pattern Detection**: Identifies overused passwords, keyboard walks (e.g., `qwerty`), dictionary words, and sequences.
- **Entropy & Search Space**: Mathematically calculates the bits of entropy and the raw number of possible combinations.
- **Cryptographic Demo**: Generates a real-time SHA-256 hash to visualize password storage concepts.
- **Intelligent Feedback**: Provides customized, actionable recommendations to improve weak passwords.

## Installation

```bash
git clone https://github.com/yourusername/passwdx.git
cd passwdx
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Follow the interactive prompt to analyze your password!

## Educational Goals
This tool is perfect for learning about:
* Password usability vs. security
* Brute-force optimization
* Avalanche effect in hashing
* Secure password storage best practices (Argon2id, bcrypt)

---
*Built as a learning-focused cybersecurity portfolio project.*
