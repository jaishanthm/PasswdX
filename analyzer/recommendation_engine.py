import random
from analyzer.scorer import PENALTIES

SECURITY_TIPS = [
    "Long passwords are generally stronger than complex short passwords.",
    "Avoid using names, birthdays, or common words.",
    "Consider using a passphrase instead of a single word.",
    "Do not reuse passwords across multiple sites.",
    "Use a password manager to securely store and generate passwords."
]

def generate_recommendations(validation_results: dict, weaknesses: list, entropy: float = None) -> list:
    recommendations = []
    
    if not validation_results.get("length"):
        recommendations.append("Increase password length to at least 8 characters")
    if not validation_results.get("uppercase"):
        recommendations.append("Add uppercase letters")
    if not validation_results.get("lowercase"):
        recommendations.append("Add lowercase letters")
    if not validation_results.get("number"):
        recommendations.append("Add numbers")
    if not validation_results.get("special"):
        recommendations.append("Add special characters")
        
    if "Common Password" in weaknesses:
        recommendations.append("Avoid common passwords")
    if "Sequential Pattern" in weaknesses:
        recommendations.append("Remove predictable sequences")
    if "Repeated Characters" in weaknesses:
        recommendations.append("Avoid repeating characters")
    if "Keyboard Pattern" in weaknesses:
        recommendations.append("Avoid keyboard sequences like 'qwerty'")
    if "Dictionary Word" in weaknesses:
        recommendations.append("Avoid dictionary words")
        recommendations.append("Contains predictable word patterns. Entropy can be improved by using multiple unrelated words.")
        
    if entropy is not None and entropy < 60:
        recommendations.append("Increase length to 16+ characters for significantly higher entropy")
        
    return recommendations

def estimate_improved_score(current_score: int, validation_results: dict, weaknesses: list) -> int:
    # If they follow all recommendations, their score would be 100
    # To provide a realistic but encouraging estimate, we calculate the score if they fix the weaknesses
    # and any missing complexity up to a max of 100.
    
    # Let's say fixing recommendations restores lost points. 
    # But since score might be floored at 0, we'll just calculate a conservative realistic gain.
    gain = 0
    for key, passed in validation_results.items():
        if not passed:
            gain += 20
    for w in weaknesses:
        gain += PENALTIES.get(w, 0)
        
    # Provide a realistic improved score (e.g. if they only fix some things, we show a conservative estimate, but here we show if they fix everything)
    improved = current_score + gain
    # If the score was heavily negative internally, it might not hit 100, so we just return 100 if they fix everything.
    return 100 if improved > 0 else 100

def get_security_tip() -> str:
    return random.choice(SECURITY_TIPS)
