from typing import List
from collections import Counter

def sum_of_words_you_know(words: List[str], chars: str) -> int:
    """
    Given a list of words 'words' and a string 'chars', representing a character set,
    this function calculates the sum of the lengths of the words in 'words' that can be
    formed using the letters in 'chars'. Each letter in 'chars' can only be used once
    per word.

    Examples:
    >>> sum_of_words_you_know(["cat", "bt", "hat", "tree"], "atach")
    6
    >>> sum_of_words_you_know(["hello", "world", "leetcode"], "welldonehoneyr")
    10
    """
    char_counts = Counter(chars)
    total_length = 0
    
    for word in words:
        word_counts = Counter(word)
        can_form = True
        for char, count in word_counts.items():
            if char_counts[char] < count:
                can_form = False
                break
        
        if can_form:
            total_length += len(word)
            
    return total_length