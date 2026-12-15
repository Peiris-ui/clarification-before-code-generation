def arrange_cards_for_max_number(cards: str) -> int:
    n5 = cards.count('5')
    n0 = cards.count('0')
    
    if n0 == 0:
        return -1
    
    k = (n5 // 9) * 9
    result_str = '5' * k + '0' * n0
    
    return int(result_str)