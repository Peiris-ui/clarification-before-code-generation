from typing import List

def max_product_partition(n: int, m: int) -> List[int]:
    """Finds m positive integers that sum up to n and have the maximum possible product. If multiple solutions exist, 
    returns the one with the lexicographically smallest sequence.
    >>> max_product_partition(6, 3)
    [2, 2, 2]
    """
    base = n // m
    remainder = n % m
    
    # We need (m - remainder) numbers of value 'base' and 'remainder' numbers of value 'base + 1'
    # To get lexicographically smallest sequence, put smaller values first
    result = [base] * (m - remainder) + [(base + 1)] * remainder
    
    return result