from typing import List, Union

def previous_permutation(n: int, permutation: str) -> Union[List[int], str]:
    """Find the previous lexicographical permutation of a given sequence.
    If the current permutation is the first one in lexicographical order, it returns 'ERROR'.
    The function takes the number of elements and the current permutation as arguments.

    Example usage:
    >>> previous_permutation(3, "1 2 3")
    'ERROR' # as '1 2 3' is the first permutation.

    >>> previous_permutation(4, "1 3 4 2")
    [1, 3, 2, 4] # as it's the previous permutation in lexicographical order.
    """
    arr = list(map(int, permutation.split()))
    
    if len(arr) != n:
        return 'ERROR'
    
    # Find the largest index i such that arr[i] > arr[i+1]
    i = -1
    for k in range(n - 2, -1, -1):
        if arr[k] > arr[k + 1]:
            i = k
            break
    
    if i == -1:
        return 'ERROR'
    
    # Find the largest index j > i such that arr[j] < arr[i]
    j = -1
    for k in range(n - 1, i, -1):
        if arr[k] < arr[i]:
            j = k
            break
    
    # Swap arr[i] and arr[j]
    arr[i], arr[j] = arr[j], arr[i]
    
    # Reverse the sub-array from i+1 to end
    left, right = i + 1, n - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    
    return arr