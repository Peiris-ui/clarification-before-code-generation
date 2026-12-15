import re
from typing import Tuple

def find_longest_and_shortest_word(sentence: str) -> Tuple[str, str]:
    words = re.findall(r'[A-Za-z]+', sentence)
    if not words:
        return ("", "")
    longest = shortest = words[0]
    for word in words[1:]:
        if len(word) > len(longest):
            longest = word
        elif len(word) < len(shortest):
            shortest = word
    return (longest, shortest)