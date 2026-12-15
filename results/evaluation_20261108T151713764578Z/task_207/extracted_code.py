def arrange_cards_for_max_number(cards: str) -> int:
    card_list = cards.split()
    n5 = sum(1 for card in card_list if card == '5')
    n0 = sum(1 for card in card_list if card == '0')
    
    # Need at least one 0 to place at the end (for divisibility by 10)
    if n0 == 0:
        return -1
    
    # Find max number of 5s that is divisible by 9 and <= n5
    # For divisibility by 9, sum of digits must be divisible by 9
    # Sum = n5 * 5, so n5 must be divisible by 9 (since gcd(5,9)=1)
    max_5 = (n5 // 9) * 9
    
    # If we can't use any 5s but have zeros, return 0
    if max_5 == 0:
        return 0
    
    # Arrange: all selected 5s followed by all available 0s
    result = '5' * max_5 + '0' * n0
    return int(result)