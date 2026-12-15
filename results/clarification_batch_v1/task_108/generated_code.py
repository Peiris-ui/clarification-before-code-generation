from typing import List, Tuple, Union

def check_matrix_parity(matrix: List[List[int]]) -> Union[str, Tuple[int, int]]:
    n = len(matrix)
    if n == 0:
        return "OK"
    
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(matrix[i][j] for i in range(n)) for j in range(n)]

    odd_rows = [i for i, s in enumerate(row_sums) if s % 2 != 0]
    odd_cols = [j for j, s in enumerate(col_sums) if s % 2 != 0]

    if not odd_rows and not odd_cols:
        return "OK"
    
    if len(odd_rows) == 1 and len(odd_cols) == 1:
        return (odd_rows[0], odd_cols[0])
    
    return "Corrupt"