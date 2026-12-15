from typing import List

def diagonal_sum(matrix: List[List[int]]) -> int:
    """
    Returns the sum of elements on the main diagonal and the secondary diagonal of a square matrix,
    counting the intersecting elements only once.
    Assumes the input is a square matrix.
    >>> diagonal_sum([[1,2,3], [4,5,6], [7,8,9]])
    25
    >>> diagonal_sum([[1,1], [1,1]])
    4
    >>> diagonal_sum([[5]])
    5
    >>> diagonal_sum([[1,2], [3,4]])
    10
    >>> diagonal_sum([[2,0,0], [0,1,0], [0,0,3]])
    6
    """
    n = len(matrix)
    total = 0
    for i in range(n):
        total += matrix[i][i]
        if i != n - 1 - i:
            total += matrix[i][n - 1 - i]
    return total