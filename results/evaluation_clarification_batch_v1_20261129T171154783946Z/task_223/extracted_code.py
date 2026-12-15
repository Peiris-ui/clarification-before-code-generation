from typing import List

def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    """This function finds the next greater element for each element in nums1 from nums2.
    For each element x in nums1, the next greater element is the first element greater than x
    to the right of x in nums2. If no such element exists, use an integer indicating that no greater element was found.

    Examples:
    >>> next_greater_element([1, 2], [1, 2, 3])
    [2, 3]
    """
    # Dictionary to store the next greater element for each number in nums2
    next_greater_map = {}
    stack = []

    # Iterate through nums2 to find next greater elements using a monotonic stack
    for num in nums2:
        while stack and num > stack[-1]:
            prev_num = stack.pop()
            next_greater_map[prev_num] = num
        stack.append(num)

    # Build the result list based on nums1
    result = []
    for num in nums1:
        result.append(next_greater_map.get(num, -1))

    return result