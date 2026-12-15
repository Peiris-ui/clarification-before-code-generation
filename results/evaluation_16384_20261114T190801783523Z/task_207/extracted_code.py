def arrange_cards_for_max_number(cards: str) -> int:
    # Split the input string to get individual card values
    card_values = cards.split()
    
    # Count 5s and 0s
    count_5 = sum(1 for c in card_values if c == '5')
    count_0 = sum(1 for c in card_values if c == '0')
    
    # If no 0s, we can't form a number divisible by 10
    if count_0 == 0:
        return -1
    
    # For divisibility by 9, the sum of digits must be divisible by 9
    # Sum = count_5 * 5
    # For this to be divisible by 9, count_5 must be a multiple of 9 (since gcd(5,9)=1)
    
    if count_5 % 9 == 0:
        # We can use all 5s and all 0s
        # Put all 5s first, then all 0s to form the largest number
        result = '5' * count_5 + '0' * count_0
        return int(result)
    else:
        # We can't use any 5s, just return 0
        return 0