from typing import List, Tuple, Union

def check_matrix_parity(matrix: List[List[int]]) -> Union[str, Tuple[int, int]]:
    """
    Check if a given n x n matrix of 0s and 1s has an even number of 1s in each row and column. 
    If not, determine if changing one element can achieve this condition.

    This function returns "OK" if the matrix already meets the condition. 
    If changing one element can meet the condition, it returns the row and column index of that element. 
    If neither is possible, it returns "Corrupt".
    """
    n = len(matrix)
    
    # Calculate row sums and find rows with odd sums
    odd_rows = []
    for i in range(n):
        if sum(matrix[i]) % 2 != 0:
            odd_rows.append(i)
    
    # Calculate column sums and find columns with odd sums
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