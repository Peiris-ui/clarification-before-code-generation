from typing import List

def min_path_sum(grid: List[List[int]]) -> int:
    """
    Given a grid of non-negative integers grid, find the minimum sum of a path from the top-left corner to the bottom-right corner.
    Each time, you can move either down or right by one step.

    Args:
        grid: A 2D list of non-negative integers.

    Returns:
        The minimum sum of a path from the top-left corner to the bottom-right corner.

    Example 1:
        >>> min_path_sum([[1,3,1],[1,5,1],[4,2,1]])
        7
        # Explanation: The minimum sum path is 1->3->1->1->1.

    Example 2:
        >>> min_path_sum([[1,2,3],[4,5,6]])
        12
    """
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    
    # First row
    for j in range(1, n):
        grid[0][j] += grid[0][j-1]
        
    # First column
    for i in range(1, m):
        grid[i][0] += grid[i-1][0]
        
    # Rest of the grid
    for i in range(1, m):
        for j in range(1, n):
            grid[i][j] += min(grid[i-1][j], grid[i][j-1])
            
    return grid[-1][-1]