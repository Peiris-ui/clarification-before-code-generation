from typing import List

def generate_snail_matrix(n: int) -> List[List[int]]:
    """
    This function generates a snail matrix of size n x n.
    A snail matrix is a square matrix filled with numbers from 1 to n^2 in a spiral pattern,
    starting from the top-left corner and spiraling inwards in a clockwise direction.

    Args:
        n (int): The size of the matrix.

    Returns:
        A 2D list representing the snail matrix.

    Example:
    >>> generate_snail_matrix(3)
    [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    >>> generate_snail_matrix(2)
    [[1, 2], [4, 3]]
    """
    if n == 0:
        return []

    matrix = [[0] * n for _ in range(n)]
    top, bottom = 0, n - 1
    left, right = 0, n - 1
    num = 1

    while num <= n * n:
        # Traverse Right
        for i in range(left, right + 1):
            matrix[top][i] = num
            num += 1
        top += 1

        # Traverse Down
        for i in range(top, bottom + 1):
            matrix[i][right] = num
            num += 1
        right -= 1

        # Traverse Left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                matrix[bottom][i] = num
                num += 1
            bottom -= 1

        # Traverse Up
        if left <= right:
            for i in range(bottom, top - 1, -1):
                matrix[i][left] = num
                num += 1
            left += 1

    return matrix