from typing import Tuple

def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def is_lucky_word(word: str) -> Tuple[str, int]:
    """
    Determine if a word is a Lucky Word and calculate maxn - minn.

    A word is considered a Lucky Word if the difference between the maximum and minimum
    frequencies of letters in the word is a prime number.

    Args:
        word (str): The input word containing only lowercase letters.

    Returns:
        Tuple[str, int]: A tuple containing two elements:
            - If the word is a Lucky Word, the first element is "Lucky Word", otherwise "No Answer".
            - The second element is the value of maxn - minn, where maxn is the maximum frequency of
              a letter in the word, and minn is the minimum frequency of a letter in the word.
    """
    # Count frequency of each letter
    freq = {}
    for char in word:
        freq[char] = freq.get(char, 0) + 1
    
    if not freq:
        return ("No Answer", 0)
    
    maxn = max(freq.values())
    minn = min(freq.values())
    
    difference = maxn - minn
    
    if is_prime(difference):
        return ("Lucky Word", difference)
    else:
        return ("No Answer", 0)