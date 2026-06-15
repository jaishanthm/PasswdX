PENALTIES = {
    "Common Password": 40,
    "Sequential Pattern": 20,
    "Repeated Characters": 15,
    "Keyboard Pattern": 20,
    "Dictionary Word": 15
}

def calculate_score(validation_results: dict, weaknesses: list = None) -> int:
    score = 0
    for key, passed in validation_results.items():
        if passed:
            score += 20
            
    if weaknesses:
        for weakness in weaknesses:
            score -= PENALTIES.get(weakness, 0)
            
    return max(0, score)

def get_strength(score: int) -> str:
    if score <= 20:
        return "Very Weak"
    elif score <= 40:
        return "Weak"
    elif score <= 60:
        return "Moderate"
    elif score <= 80:
        return "Strong"
    return "Very Strong"
