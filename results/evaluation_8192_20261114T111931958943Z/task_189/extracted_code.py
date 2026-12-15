from typing import List

def max_prime_factor_in_list(numbers: List[int]) -> int:
    def get_largest_prime_factor(n: int) -> int:
        if n <= 1:
            return 0
        largest = 1
        d = 2
        while d * d <= n:
            while n % d == 0:
                largest = d
                n //= d
            d += 1
        if n > 1:
            largest = n
        return largest

    max_num = numbers[0]
    max_p = get_largest_prime_factor(max_num)
    
    for num in numbers[1:]:
        p = get_largest_prime_factor(num)
        if p > max_p:
            max_p = p
            max_num = num
            
    return max_num