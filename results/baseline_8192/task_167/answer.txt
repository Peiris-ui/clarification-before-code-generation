from typing import List
from collections import Counter

def sum_of_words_you_know(words: List[str], chars: str) -> int:
    chars_count = Counter(chars)
    total_length = 0
    for word in words:
        if Counter(word) <= chars_count:
            total_length += len(word)
    return total_length