from typing import List, Union

def previous_permutation(n: int, permutation: str) -> Union[List[int], str]:
    # Parse the input string into a list of integers
    arr = [int(x) for x in permutation.split()]
    
    # Find the first element from right that is greater than its next element
    i = n - 2
    while i >= 0 and arr[i] <= arr[i + 1]:
        i -= 1
    
    # If no such element exists, this is the first permutation
    if i < 0:
        return 'ERROR'
    
    # Find the rightmost element smaller than arr[i]
    j = n - 1
    while arr[j] >= arr[i]:
        j -= 1
    
    # Swap arr[i] and arr[j]
    arr[i], arr[j] = arr[j], arr[i]
    
    # Reverse the suffix after position i
    arr[i + 1:] = arr[i + 1:][::-1]
    
    return arr