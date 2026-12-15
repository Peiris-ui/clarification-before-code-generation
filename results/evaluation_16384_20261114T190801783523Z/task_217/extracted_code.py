from typing import List

def rotate(matrix: List[List[int]]) -> List[List[int]]:
    n = len(matrix)
    transposed = [[matrix[j][i] for j in range(n)] for i in range(n)]
    return [row[::-1] for row in transposed]

def can_be_equal_by_rotation(mat: List[List[int]], target: List[List[int]]) -> bool:
    current = mat
    for _ in range(4):
        if current == target:
            return True
        current = rotate(current)
    return False