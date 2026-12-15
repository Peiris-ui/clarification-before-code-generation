from typing import List, Tuple

def max_herb_value(T: int, M: int, herb_data: List[Tuple[int, int]]) -> int:
    dp = [0] * (T + 1)
    
    for time, value in herb_data:
        for w in range(T, time - 1, -1):
            if dp[w - time] + value > dp[w]:
                dp[w] = dp[w - time] + value
                
    return dp[T]