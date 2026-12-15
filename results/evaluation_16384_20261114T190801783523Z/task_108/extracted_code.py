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
    
    # Check row parities
    odd_rows = []
    for i in range(n):
        if sum(matrix[i]) % 2 != 0:
            odd_rows.append(i)
    
    # Check column parities
    odd_cols = []
    for j in range(n):
        col_sum = sum(matrix[i][j] for i in range(n))
        if col_sum % 2 != 0:
            odd_cols.append(j)
    
    # If no rows or columns have odd sums, return "OK"
    if len(odd_rows) == 0 and len(odd_cols) == 0:
        return "OK"
    
    # If exactly one row and one column have odd sums, we can fix it by flipping their intersection
    if len(odd_rows) == 1 and len(odd_cols) == 1:
        return (odd_rows[0], odd_cols[0])
    
    # Otherwise, it's corrupt
    return "Corrupt"