from typing import List

def split_array_same_average(nums: List[int]) -> bool:
    """
    Check if it is possible to split the given integer list into two non-empty lists
    with the same average.
    """
    n = len(nums)
    total_sum = sum(nums)
    
    # Try all possible split sizes k from 1 to n-1
    for k in range(1, n):
        # Check if we can have a subset of size k with the right sum
        target_sum = total_sum * k / n
        
        # If target_sum is not an integer, skip this k
        if total_sum * k % n != 0:
            continue
        
        target_sum = int(total_sum * k / n)
        
        # Use DP to check if there's a subset of size k with sum = target_sum
        # dp[s][j] = True if we can pick j elements with sum s
        dp = [[False] * (k + 1) for _ in range(target_sum + 1)]
        dp[0][0] = True
        
        for num in nums:
            for s in range(target_sum, num - 1, -1):
                for j in range(k, 0, -1):
                    if dp[s - num][j - 1]:
                        dp[s][j] = True
        
        if dp[target_sum][k]:
            return True
    
    return False