from typing import List

def maximum_minimum_distance(stalls: List[int], cows: int) -> int:
    stalls.sort()
    
    def can_place_cows(min_dist, count):
        last_pos = stalls[0]
        placed = 1
        for i in range(1, len(stalls)):
            if stalls[i] - last_pos >= min_dist:
                placed += 1
                last_pos = stalls[i]
                if placed == count:
                    return True
        return False

    low = 0
    high = stalls[-1] - stalls[0]
    ans = 0
    
    while low <= high:
        mid = (low + high) // 2
        if can_place_cows(mid, cows):
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
            
    return ans