from typing import List

def find_words_same_row(words: List[str]) -> List[str]:
    row1 = "qwertyuiop"
    row2 = "asdfghjkl"
    row3 = "zxcvbnm"
    
    result = []
    for word in words:
        w_lower = word.lower()
        if not w_lower:
            continue
        
        first_char = w_lower[0]
        
        if first_char in row1:
            target_row = row1
        elif first_char in row2:
            target_row = row2
        elif first_char in row3:
            target_row = row3
        else:
            continue
            
        if all(c in target_row for c in w_lower):
            result.append(word)
            
    return result