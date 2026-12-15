from typing import Set, Tuple

def count_maze_paths(n: int, m: int, t: int, start: Tuple[int, int], end: Tuple[int, int], obstacles: Set[Tuple[int, int]]) -> int:
    """
    Counts the number of unique paths from a start point to an end point in a maze.

    The maze is represented as an n x m grid with t obstacles. 
    Obstacles are represented as a set of coordinates and are impassable.

    Movement is allowed only up, down, left, or right by one grid cell at time.
    Each cell can be visited at most once in a path.

    The function takes the dimensions of the maze (n, m), the number of obstacles (t),
    the start coordinates (start), the end coordinates (end),
    and a set of obstacle coordinates.

    Example:
    >>> count_maze_paths(3, 3, 1, (1, 1), (3, 3), {(2, 2)})
    2
    """
    
    # Check if start or end is an obstacle
    if start in obstacles or end in obstacles:
        return 0
    
    # Directions: up, down, left, right
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    def dfs(r: int, c: int, visited: Set[Tuple[int, int]]) -> int:
        # Check if we reached the end
        if (r, c) == end:
            return 1
        
        count = 0
        
        # Try all four directions
        for dr, dc in directions:
            new_r, new_c = r + dr, c + dc
            
            # Check bounds
            if 0 <= new_r < n and 0 <= new_c < m:
                # Check if not obstacle and not visited
                if (new_r, new_c) not in obstacles and (new_r, new_c) not in visited:
                    visited.add((new_r, new_c))
                    count += dfs(new_r, new_c, visited)
                    visited.remove((new_r, new_c))  # Backtrack
        
        return count
    
    # Start DFS from start position
    visited = {start}
    return dfs(start[0], start[1], visited)