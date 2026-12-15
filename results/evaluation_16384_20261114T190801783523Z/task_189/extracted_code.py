from typing import List

def max_prime_factor_in_list(numbers: List[int]) -> int:
    """
    Finds the number with the largest prime factor in a given list of numbers.

    The function iterates through each number in the list and calculates its largest prime factor. 
    It then compares these factors to find the number with the largest prime factor.

    Arguments:
    - numbers: A list of integers.

    Returns:
    - The number from the list that has the largest prime factor.

    Examples:
    >>> max_prime_factor_in_list([36, 38, 40, 42])
    38
    >>> max_prime_factor_in_list([10, 15, 21, 22])
    22
    >>> max_prime_factor_in_list([7, 11, 13, 19])
    19
    """
    
    def get_largest_prime_factor(n: int) -> int:
        if n <= 1:
            return 0
        
        largest = 0
        d = 2
        while d * d <= n:
            while n % d == 0:
                largest = d
                n //= d
            d += 1
        if n > 1:
            largest = n
        return largest
    
    max_factor = -1
    result_number = numbers[0]
    
    for num in numbers:
        factor = get_largest_prime_factor(num)
        if factor > max_factor:
            max_factor = factor
            result_number = num
    
    return result_number