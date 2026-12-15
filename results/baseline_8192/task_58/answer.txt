from typing import List, Tuple

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def goldbach_conjecture(N: int) -> List[Tuple[int, int, int]]:
    """This function tests Goldbach's conjecture for even numbers from 4 to N.
    Goldbach's conjecture states that every even number greater than 2 can be expressed as the sum of two prime numbers.
    For each even number, the function finds the pair of prime numbers that add up to it, preferring the pair with the smallest first number.

    Example Usage:
    >>> goldbach_conjecture(10)
    [(4, 2, 2), (6, 3, 3), (8, 3, 5), (10, 3, 7)]
    """
    results = []
    for even_num in range(4, N + 1, 2):
        for p1 in range(2, even_num // 2 + 1):
            if is_prime(p1) and is_prime(even_num - p1):
                results.append((even_num, p1, even_num - p1))
                break
    return results