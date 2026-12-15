def is_password_secure(password: str) -> str:
    """Determines if a given password is secure based on specific criteria.
    A secure password must:
    1. Be at least 8 characters long and no more than 16 characters.
    2. Include characters from at least three of the following categories:
       - Uppercase letters (A-Z)
       - Lowercase letters (a-z)
       - Numbers (0-9)
       - Special symbols (~, !, @, #, $, %, ^)

    Examples:
    >>> is_password_secure("Password123!")
    "YES"
    >>> is_password_secure("short")
    "NO"
    >>> is_password_secure("LongPasswordWithoutNumbersOrSymbols")
    "NO"
    """
    if not (8 <= len(password) <= 16):
        return "NO"

    categories = set()
    for char in password:
        if 'A' <= char <= 'Z':
            categories.add('uppercase')
        elif 'a' <= char <= 'z':
            categories.add('lowercase')
        elif '0' <= char <= '9':
            categories.add('numbers')
        elif char in '~!@#$%^':
            categories.add('special')

    if len(categories) >= 3:
        return "YES"
    else:
        return "NO"