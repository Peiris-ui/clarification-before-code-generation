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
        
        target_sum = int(target_sum)
        
        # Use DP to check if we can find a subset of size k with sum = target_sum
        # dp[j][s] = True if we can pick j elements with sum s
        dp = [[False] * (target_sum + 1) for _ in range(k + 1)]
        dp[0][0] = True
        
        for num in nums:
            for j in range(k, 0, -1):
                for s in range(target_sum, num - 1, -1):
                    if dp[j-1][s-num]:
                        dp[j][s] = True
        
        if dp[k][target_sum]:
            return True
    
    return False