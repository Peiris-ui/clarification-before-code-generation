from typing import List, Tuple, Set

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
    
    # Group lines by slope to identify parallel lines
    slopes = {}
    for slope, intercept in lines:
        if slope not in slopes:
            slopes[slope] = []
        slopes[slope].append(intercept)
    
    # Sort unique slopes
    sorted_slopes = sorted(slopes.keys())
    
    regions = 1  # Start with the whole plane as one region
    
    for i, slope in enumerate(sorted_slopes):
        intercepts = slopes[slope]
        
        # Count how many existing lines this slope intersects at distinct points
        intersections: Set[Tuple[float, float]] = set()
        
        for j in range(i):
            prev_slope = sorted_slopes[j]
            if prev_slope != slope:  # Not parallel
                # Find intersection point
                # y = slope * x + intercept1
                # y = prev_slope * x + intercept2
                # (slope - prev_slope) * x = intercept2 - intercept1
                
                numerator = intercepts[0] - intercepts[j]
                denominator = slope - prev_slope
                
                if denominator != 0:
                    x = numerator / denominator
                    y = slope * x + intercepts[0]
                    intersections.add((x, y))
        
        # Each new line adds (number of distinct intersection points + 1) regions
        regions += len(intersections) + 1
    
    return regions