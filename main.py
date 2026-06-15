from analyzer.validator import validate_password
from analyzer.scorer import calculate_score, get_strength
from analyzer.pattern_detector import analyze_patterns
from analyzer.recommendation_engine import generate_recommendations, estimate_improved_score
from analyzer.entropy import calculate_entropy, calculate_search_space, format_search_space
from analyzer.hashing import calculate_sha256

def main():
    password = input("Enter Password: ")
    
    validation = validate_password(password)
    weaknesses = analyze_patterns(password)
    score = calculate_score(validation, weaknesses)
    strength = get_strength(score).upper()
    
    entropy = calculate_entropy(password, validation)
    search_space = calculate_search_space(password, validation)
    
    recommendations = generate_recommendations(validation, weaknesses, entropy)
    
    print("\n==================================")
    print("PasswdX - SECURITY REPORT")
    print("==================================")
    
    print("\nPassword Length:")
    print(f"{len(password)}")
        
    print("\nComplexity:")
    print(f"{'✓' if validation['uppercase'] else '✗'} Uppercase")
    print(f"{'✓' if validation['lowercase'] else '✗'} Lowercase")
    print(f"{'✓' if validation['number'] else '✗'} Numbers")
    print(f"{'✓' if validation['special'] else '✗'} Special Characters")
    
    print("\nPatterns:")
    if not weaknesses:
        print("✓ No weaknesses found")
    else:
        for w in weaknesses:
            print(f"✗ {w}")
            
    print(f"\nScore:\n{score}/100")
    print(f"\nStrength:\n{strength.capitalize()}")
    
    print(f"\nEntropy:\n{entropy:.1f} bits")
    print(f"\nSearch Space:\n{format_search_space(search_space)} possibilities")
    
    sha256_hash = calculate_sha256(password)
    print(f"\nSHA-256 Hash:\n{sha256_hash[:16]}...")
    
    if recommendations:
        print("\nRecommendations:")
        for r in recommendations:
            print(f"• {r}")
            
    print("\nSecurity Note:")
    print("Use Argon2id or bcrypt instead of plain SHA-256 for password storage.")

if __name__ == "__main__":
    main()
