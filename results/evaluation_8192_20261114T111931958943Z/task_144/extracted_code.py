from typing import List
from collections import Counter

def find_concatenated_substrings(s: str, words: List[str]) -> List[int]:
    if not s or not words:
        return []
    
    word_len = len(words[0])
    total_len = len(words) * word_len
    
    result = []
    
    for i in range(len(s) - total_len + 1):
        seen = Counter()
        valid = True
        
        for j in range(i, i + total_len, word_len):
            chunk = s[j:j + word_len]
            if chunk not in words:
                valid = False
                break
            seen[chunk] += 1
        
        if valid and seen == Counter(words):
            result.append(i)
    
    return result