from typing import List
from collections import Counter

def find_concatenated_substrings(s: str, words: List[str]) -> List[int]:
    if not s or not words:
        return []
    
    word_len = len(words[0])
    num_words = len(words)
    total_len = word_len * num_words
    
    result = []
    
    for i in range(len(s) - total_len + 1):
        substring = s[i:i + total_len]
        
        # Split into chunks of word length
        chunks = [substring[j:j + word_len] for j in range(0, total_len, word_len)]
        
        # Check if all chunks match the words (with same counts)
        if Counter(chunks) == Counter(words):
            result.append(i)
    
    return result