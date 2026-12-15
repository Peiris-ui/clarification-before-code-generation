from typing import List

def find_words_same_row(words: List[str]) -> List[str]:
    row1 = set("qwertyuiop")
    row2 = set("asdfghjkl")
    row3 = set("zxcvbnm")
    
    result = []
    for word in words:
        if not word:
            continue
        
        lower_word = word.lower()
        first_char = lower_word[0]
        
        if first_char in row1:
            target_row = row1
        elif first_char in row2:
            target_row = row2
        elif first_char in row3:
            target_row = row3
        else:
            continue
        
        is_same_row = True
        for char in lower_word:
            if char not in target_row:
                is_same_row = False
                break
        
        if is_same_row:
            result.append(word)
    
    return result