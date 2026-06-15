import hashlib

def calculate_sha256(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def demonstrate_avalanche(password: str) -> tuple:
    hash1 = calculate_sha256(password)
    # Alter the password slightly
    if password:
        last_char = password[-1]
        new_char = '?' if last_char != '?' else '!'
        altered_password = password[:-1] + new_char
    else:
        altered_password = '?'
        
    hash2 = calculate_sha256(altered_password)
    return altered_password, hash1, hash2
