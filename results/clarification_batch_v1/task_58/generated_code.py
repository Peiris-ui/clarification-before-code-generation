from typing import List, Tuple

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def goldbach_conjecture(N: int) -> List[Tuple[int, int, int]]:
    result = []
    for even in range(4, N + 1, 2):
        found = False
        for p in range(2, even // 2 + 1):
            if is_prime(p) and is_prime(even - p):
                result.append((even, p, even - p))
                break
    return result