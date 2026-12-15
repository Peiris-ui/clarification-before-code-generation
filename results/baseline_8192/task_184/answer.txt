from typing import List, Tuple

def count_plane_sections(lines: List[Tuple[int, int]]) -> int:
    """
    Calculates the number of distinct sections formed on a plane by a given set of lines.

    Each line is represented by a tuple (slope, y-intercept), following the equation y = slope * x + y-intercept.
    This function assumes lines are not overlapping and parallel lines do not contribute to new sections.

    Arguments:
    - lines: A list of tuples, where each tuple represents a line on the plane with its slope and y-intercept as (int, int).

    Returns:
    - An integer representing the total number of distinct sections formed on the plane.
    """
    if not lines:
        return 0
    
    # Remove duplicate lines (same slope and intercept)
    unique_lines = list(set(lines))
    n = len(unique_lines)
    
    if n == 1:
        return 2  # One line divides the plane into 2 regions
    
    # Group lines by slope to identify parallel lines
    slopes = {}
    for slope, intercept in unique_lines:
        slopes[slope] = slopes.get(slope, []) + [intercept]
    
    # Count how many groups of parallel lines exist
    num_parallel_groups = len(slopes)
    
    # Find all intersection points between non-parallel lines
    intersections = set()
    for i in range(n):
        for j in range(i + 1, n):
            s1, y1 = unique_lines[i]
            s2, y2 = unique_lines[j]
            
            if s1 != s2:  # Not parallel
                x = (y2 - y1) / (s1 - s2)
                y = s1 * x + y1
                intersections.add((x, y))
    
    num_intersections = len(intersections)
    
    # Calculate sections using the formula for arrangements of lines:
    # For n lines in general position: regions = n(n+1)/2 + 1
    # Adjust for parallel and concurrent lines
    
    # Start with base case (no lines = 0 sections per problem spec)
    sections = 0
    
    # Add contributions from each line based on intersections
    # Each new line adds (number of existing intersection points it creates + 1) regions
    current_intersections = 0
    for i in range(n):
        s_i, y_i = unique_lines[i]
        new_intersections = 0
        for j in range(i + 1, n):
            s_j, y_j = unique_lines[j]
            if s_i != s_j:
                x = (y_j - y_i) / (s_i - s_j)
                y = s_i * x + y_i
                current_intersections += 1
        
        sections += current_intersections + 1
    
    return sections