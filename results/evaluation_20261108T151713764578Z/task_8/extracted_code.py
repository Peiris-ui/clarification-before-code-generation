from typing import List

def max_product_partition(n: int, m: int) -> List[int]:
    """Finds m positive integers that sum up to n and have the maximum possible product. If multiple solutions exist, 
    returns the one with the lexicographically smallest sequence."""
    
    base = n // m
    remainder = n % m
    
    # Create list with (m - remainder) copies of base and remainder copies of (base + 1)
    result = [base] * (m - remainder) + [(base + 1)] * remainder
    
    return result