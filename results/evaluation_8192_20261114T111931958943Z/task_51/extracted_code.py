def total_time(floors: list[int]) -> int:
    """
    Calculates the total time for an elevator trip given the floors each passenger wishes to visit.
    The elevator takes 6 seconds to go up a floor, 4 seconds to go down a floor,
    5 seconds for each stop to open the door (only if someone is getting off),
    and an additional 1 second for each person getting off.
    The elevator starts and ends at the ground floor (floor 0).
    >>> total_time([2, 3])
    42
    >>> total_time([1, 5, 2])
    68
    """
    if not floors:
        return 0
    
    # Sort floors to optimize elevator path
    sorted_floors = sorted(floors)
    
    current_floor = 0
    total_time = 0
    
    for floor in sorted_floors:
        # Calculate travel time between current and next floor
        if floor > current_floor:
            total_time += (floor - current_floor) * 6  # going up
        else:
            total_time += (current_floor - floor) * 4  # going down
        
        # Add stop time at this floor
        total_time += 5  # door open
        total_time += 1  # person getting off
        
        current_floor = floor
    
    # Return to ground floor
    if current_floor > 0:
        total_time += current_floor * 4  # going down
    
    return total_time