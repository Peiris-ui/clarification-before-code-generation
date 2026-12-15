def is_password_secure(password: str) -> str:
    if not (8 <= len(password) <= 16):
        return "not secure"
    
    categories = 0
    if any(c.isupper() for c in password):
        categories += 1
    if any(c.islower() for c in password):
        categories += 1
    if any(c.isdigit() for c in password):
        categories += 1
    if any(c in "~!@#$%^" for c in password):
        categories += 1
    
    return "secure" if categories >= 3 else "not secure"