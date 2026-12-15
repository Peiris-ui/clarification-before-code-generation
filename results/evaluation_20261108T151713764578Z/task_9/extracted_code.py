def count_coloring_methods(n: int, m: int) -> int:
    """
    Counts the number of different coloring methods for n squares with m colors,
    considering the requirement that adjacent squares and the first/last squares
    must have different colors.

    Args:
        n (int): The number of squares.
        m (int): The number of colors.

    Returns:
        int: The count of different coloring methods satisfying the specified conditions. Result is modulo 1000003.
    """
    MOD = 1000003
    
    if n == 1:
        return m % MOD
    
    # For circular arrangement where first and last must be different
    # Formula: (m-1)^n + (-1)^n * (m-1)
    result = pow(m - 1, n, MOD)
    
    if n % 2 == 0:
        result = (result + m - 1) % MOD
    else:
        result = (result - (m - 1)) % MOD
    
    return result