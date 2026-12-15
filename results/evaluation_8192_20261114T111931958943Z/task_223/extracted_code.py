from typing import List

def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    """This function finds the next greater element for each element in nums1 from nums2.
    For each element x in nums1, the next greater element is the first element greater than x
    to the right of x in nums2. If no such element exists, the answer is -1.

    Examples:
    >>> next_greater_element([4,1,2], [1,3,4,2])
    [-1, 3, -1]
    >>> next_greater_element([2,4], [1,2,3,4])
    [3, -1]
    """
    nge_map = {}
    stack = []

    for num in nums2:
        while stack and num > stack[-1]:
            prev = stack.pop()
            nge_map[prev] = num
        stack.append(num)

    return [nge_map.get(x, -1) for x in nums1]