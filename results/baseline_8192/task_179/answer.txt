def count_prime_pairs(even_number: int) -> int:
    limit = even_number
    is_prime = [True] * (limit + 1)
    is_prime[0] = False
    is_prime[1] = False
    
    for i in range(2, int(limit**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
                
    count = 0
    for i in range(2, limit // 2 + 1):
        if is_prime[i] and is_prime[limit - i]:
            count += 1
            
    return count