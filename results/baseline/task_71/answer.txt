from typing import List

def maximum_minimum_distance(stalls: List[int], cows: int) -> int:
    stalls.sort()
    n = len(stalls)
    
    if cows > n:
        return 0
    
    low = 0
    high = stalls[-1] - stalls[0]
    ans = 0
    
    while low <= high:
        mid = (low + high) // 2
        
        count = 1
        last_pos = stalls[0]
        
        for i in range(1, n):
            if stalls[i] - last_pos >= mid:
                count += 1
                last_pos = stalls[i]
                if count == cows:
                    break
        
        if count >= cows:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
            
    return ans