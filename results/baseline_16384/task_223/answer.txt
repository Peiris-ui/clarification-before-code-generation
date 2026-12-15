from typing import List

def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    mapping = {}
    stack = []
    
    for num in nums2:
        while stack and num > stack[-1]:
            prev = stack.pop()
            mapping[prev] = num
        stack.append(num)
        
    res = []
    for num in nums1:
        res.append(mapping.get(num, -1))
        
    return res