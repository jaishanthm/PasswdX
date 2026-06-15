import math

def calculate_character_set_size(password: str, validation_results: dict) -> int:
    size = 0
    if validation_results.get("lowercase"):
        size += 26
    if validation_results.get("uppercase"):
        size += 26
    if validation_results.get("number"):
        size += 10
    if validation_results.get("special"):
        size += 32
        
    if size == 0 and len(password) > 0:
        size = 26 # Fallback
    return size

def calculate_entropy(password: str, validation_results: dict) -> float:
    if not password:
        return 0.0
    charset_size = calculate_character_set_size(password, validation_results)
    return len(password) * math.log2(charset_size)

def get_entropy_rating(entropy: float) -> str:
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 80:
        return "Strong"
    return "Very Strong"

def calculate_search_space(password: str, validation_results: dict) -> int:
    if not password:
        return 0
    charset_size = calculate_character_set_size(password, validation_results)
    return charset_size ** len(password)

def format_search_space(search_space: int) -> str:
    if search_space < 1000:
        return str(search_space)
    
    suffixes = [
        (10**33, 'Decillion'),
        (10**30, 'Nonillion'),
        (10**27, 'Octillion'),
        (10**24, 'Septillion'),
        (10**21, 'Sextillion'),
        (10**18, 'Quintillion'),
        (10**15, 'Quadrillion'),
        (10**12, 'Trillion'),
        (10**9, 'Billion'),
        (10**6, 'Million'),
        (10**3, 'Thousand')
    ]
    
    for limit, suffix in suffixes:
        if search_space >= limit:
            value = search_space / limit
            if value >= 100:
                value_str = f"{int(value)}"
            elif value >= 10:
                value_str = f"{value:.1f}".rstrip('0').rstrip('.')
            else:
                value_str = f"{value:.2f}".rstrip('0').rstrip('.')
            return f"{value_str} {suffix}"
            
    return str(search_space)
