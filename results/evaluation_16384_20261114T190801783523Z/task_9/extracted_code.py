def count_coloring_methods(n: int, m: int) -> int:
    MOD = 1000003
    
    if n == 1:
        return m % MOD
    
    # For n >= 2, use the cycle graph formula
    # P(C_n, m) = (m-1)^n + (-1)^n * (m-1)
    result = pow(m - 1, n, MOD)
    if n % 2 == 0:
        result = (result + m - 1) % MOD
    else:
        result = (result - (m - 1)) % MOD
    
    return result