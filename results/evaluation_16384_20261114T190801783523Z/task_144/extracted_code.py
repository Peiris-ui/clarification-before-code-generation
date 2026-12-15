from typing import List
from collections import Counter

def find_concatenated_substrings(s: str, words: List[str]) -> List[int]:
    if not s or not words:
        return []
    
    word_len = len(words[0])
    num_words = len(words)
    total_len = word_len * num_words
    
    result = []
    word_count = Counter(words)
    
    for i in range(len(s) - total_len + 1):
        seen = {}
        j = i
        
        while j < len(s) and (j - i) % word_len == 0:
            word_end = j + word_len
            if word_end > len(s):
                break
            
            word = s[j:word_end]
            
            if word not in word_count:
                break
            
            seen[word] = seen.get(word, 0) + 1
            
            if seen[word] > word_count[word]:
                break
            
            j += word_len
        
        # Check if we found all words with correct frequencies
        if len(seen) == len(word_count) and all(seen[k] == v for k, v in word_count.items()):
            result.append(i)
    
    return result