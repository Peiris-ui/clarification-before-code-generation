from typing import List, Tuple

def find_amicable_numbers(limit: int) -> List[Tuple[int, int]]:
    """
    find_amicable_numbers - Finds all amicable number pairs within a specified limit.
    Amicable numbers are two different numbers so related that the sum of the proper divisors of each is equal to the other number.

    Example usage:
    >>> find_amicable_numbers(300)
    [(220, 284)]
    """
    
    def get_sum_of_divisors(n: int) -> int:
        """Calculate sum of proper divisors of n"""
        if n <= 1:
            return 0
        
        total = 1  # 1 is always a proper divisor for n > 1
        sqrt_n = int(n ** 0.5)
        
        for i in range(2, sqrt_n + 1):
            if n % i == 0:
                total += i
                other_divisor = n // i
                if other_divisor != i:
                    total += other_divisor
        
        return total
    
    amicable_pairs = []
    
    for num in range(2, limit + 1):
        sum_divisors = get_sum_of_divisors(num)
        
        # Check if sum_divisors is within limit and different from num
        if sum_divisors != num and sum_divisors < limit:
            # Check if the pair is amicable
            if get_sum_of_divisors(sum_divisors) == num:
                # Avoid duplicates by ensuring first number is smaller
                if num < sum_divisors:
                    amicable_pairs.append((num, sum_divisors))
    
    return amicable_pairs

def check(candidate):
    assert candidate(300) == [(220, 284)]
    assert candidate(2000) == [(220, 284), (1184, 1210)]
    assert len(candidate(500)) == 1
    assert len(candidate(100)) == 0
    assert candidate(3000) == [(220, 284), (1184, 1210), (2620, 2924)]

def test_check():
    check(find_amicable_numbers)

test_check()

