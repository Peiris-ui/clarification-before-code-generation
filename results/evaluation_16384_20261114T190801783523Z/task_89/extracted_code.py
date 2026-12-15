from typing import Set, Tuple

def count_maze_paths(n: int, m: int, t: int, start: Tuple[int, int], end: Tuple[int, int], obstacles: Set[Tuple[int, int]]) -> int:
    """
    Counts the number of unique paths from a start point to an end point in a maze.

    The maze is represented as an n x m grid with t obstacles. 
    Obstacles are represented as a set of coordinates and are impassable.

    Movement is allowed only up, down, left, or right by one grid cell at a time.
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
    
    count = 0
    visited = set()
    
    def dfs(x: int, y: int):
        nonlocal count
        
        # Check if we reached the end
        if (x, y) == end:
            count += 1
            return
        
        # Mark current cell as visited
        visited.add((x, y))
        
        # Explore all directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check bounds
            if 0 <= nx < n and 0 <= ny < m:
                # Check if not obstacle and not visited
                if (nx, ny) not in obstacles and (nx, ny) not in visited:
                    dfs(nx, ny)
        
        # Backtrack
        visited.remove((x, y))
    
    # Start DFS from start position
    dfs(start[0], start[1])
    
    return count