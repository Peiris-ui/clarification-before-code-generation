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

def count_prime_pairs(even_number: int) -> int:
    """
    Calculates the number of different prime pairs whose sum equals a given even number.

    The function accepts a single argument, even_number, which is an even number greater than 6 and less than 32767.
    It returns the count of distinct prime pairs whose sum equals the given even number.
    A prime pair is considered distinct if the primes in the pair are different, regardless of their order.

    Example:
    >>> count_prime_pairs(10)
    2 # (since 10 can be expressed as 3+7 and 5+5)
    >>> count_prime_pairs(14)
    2 # (since 14 can be expressed as 3+11 and 7+7)
    """
    count = 0
    limit = even_number // 2
    for i in range(2, limit + 1):
        if is_prime(i) and is_prime(even_number - i):
            count += 1
    return count