def is_divisible_into_three_palindromes(s: str) -> bool:
    n = len(s)
    
    def is_palindrome(sub: str) -> bool:
        return sub == sub[::-1]
    
    for i in range(1, n-1):
        for j in range(i+1, n):
            if is_palindrome(s[0:i]) and is_palindrome(s[i:j]) and is_palindrome(s[j:n]):
                return True
    
    return False