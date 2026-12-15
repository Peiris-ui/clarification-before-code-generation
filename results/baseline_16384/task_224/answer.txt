from typing import List

def find_words_same_row(words: List[str]) -> List[str]:
    row1 = set("qwertyuiop")
    row2 = set("asdfghjkl")
    row3 = set("zxcvbnm")
    
    result = []
    for word in words:
        if not word:
            continue
        
        w_lower = word.lower()
        
        # Determine which row the first character belongs to
        first_char = w_lower[0]
        if first_char in row1:
            target_row = row1
        elif first_char in row2:
            target_row = row2
        elif first_char in row3:
            target_row = row3
        else:
            continue
        
        # Check if all characters belong to the target row
        if all(char in target_row for char in w_lower):
            result.append(word)
            
    return result