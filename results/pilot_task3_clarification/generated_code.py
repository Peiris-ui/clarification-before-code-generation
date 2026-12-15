import re
from typing import Tuple

def find_longest_and_shortest_word(sentence: str) -> Tuple[str, str]:
    words = re.findall(r'[A-Za-z]+', sentence)
    if not words:
        return ("", "")
    longest = max(words, key=len)
    shortest = min(words, key=len)
    return (longest, shortest)