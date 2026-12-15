def arrange_cards_for_max_number(cards: str) -> int:
    # Parse the input to count 5s and 0s
    card_list = cards.split()
    n5 = sum(1 for c in card_list if c == '5')
    n0 = sum(1 for c in card_list if c == '0')
    
    # Find largest multiple of 9 <= n5 (for divisibility by 9)
    n5_d = (n5 // 9) * 9
    
    # We need at least one 0 for divisibility by 10
    if n0 < 1:
        return -1
    
    # If we can't use any 5s, the result is just 0
    if n5_d == 0:
        return 0
    
    # Form the number: all used 5s followed by all available 0s
    result = '5' * n5_d + '0' * n0
    return int(result)