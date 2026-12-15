from typing import List, Union

def previous_permutation(n: int, permutation: str) -> Union[List[int], str]:
    nums = list(map(int, permutation.split()))
    
    # Find the first decreasing element from the right
    i = len(nums) - 2
    while i >= 0 and nums[i] <= nums[i + 1]:
        i -= 1
    
    if i < 0:
        return "No previous permutation"
    
    # Find the element to swap with
    j = len(nums) - 1
    while nums[j] >= nums[i]:
        j -= 1
    
    # Swap
    nums[i], nums[j] = nums[j], nums[i]
    
    # Reverse the suffix
    nums[i + 1:] = nums[i + 1:][::-1]
    
    return nums