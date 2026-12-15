def is_divisible_into_three_palindromes(s: str) -> bool:
    """
    Given a string s, check if it can be divided into three non-empty palindrome substrings.

    Args:
        s: A string.

    Returns:
        True if s can be divided into three non-empty palindrome substrings, False otherwise.
    """
    n = len(s)
    
    # Need at least 3 characters for three non-empty substrings
    if n < 3:
        return False
    
    def is_palindrome(sub: str) -> bool:
        return sub == sub[::-1]
    
    # Try all possible split points
    for i in range(1, n - 1):  # First split point (leaves at least 2 chars after)
        for j in range(i + 1, n):  # Second split point (leaves at least 1 char after)
            part1 = s[0:i]
            part2 = s[i:j]
            part3 = s[j:n]
            
            if is_palindrome(part1) and is_palindrome(part2) and is_palindrome(part3):
                return True
    
    return False