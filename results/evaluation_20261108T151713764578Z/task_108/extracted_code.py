from typing import List, Tuple, Union

def check_matrix_parity(matrix: List[List[int]]) -> Union[str, Tuple[int, int]]:
    n = len(matrix)
    
    # Count rows with odd parity
    odd_rows = []
    for i in range(n):
        if sum(matrix[i]) % 2 != 0:
            odd_rows.append(i)
    
    # Count columns with odd parity
    odd_cols = []
    for j in range(n):
        col_sum = sum(matrix[i][j] for i in range(n))
        if col_sum % 2 != 0:
            odd_cols.append(j)
    
    # Check conditions
    if len(odd_rows) == 0 and len(odd_cols) == 0:
        return "OK"
    elif len(odd_rows) == 1 and len(odd_cols) == 1:
        return (odd_rows[0], odd_cols[0])
    else:
        return "Corrupt"