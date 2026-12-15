from typing import List

def dominant_index(nums: List[int]) -> int:
    """Function to find the index of the dominant element in the list.
    The dominant element is the largest element that is at least twice as large as every other number in the list.

    Args:
        nums: List of integers.

    Returns:
        The index of the dominant element if it exists, otherwise -1.
    """
    
    if len(nums) < 2:
        return -1
    
    max_val = -float('inf')
    second_max_val = -float('inf')
    max_idx = -1
    
    for i, num in enumerate(nums):
        if num > max_val:
            second_max_val = max_val
            max_val = num
            max_idx = i
        elif num > second_max_val:
            second_max_val = num
    
    if max_val >= 2 * second_max_val:
        return max_idx
    else:
        return -1