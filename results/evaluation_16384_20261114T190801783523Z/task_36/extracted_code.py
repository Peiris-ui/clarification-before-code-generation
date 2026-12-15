from typing import List

def calculate_table_tennis_scores(record: str) -> List[List[str]]:
    """This function takes a string of table tennis match records (composed of 'W', 'L', and 'E') 
    and calculates the scores under 11-point and 21-point systems.
    'W' indicates a point won by the player, 'L' indicates a point won by the opponent, and 'E' marks the end of the record.
    The function returns two lists: the first list contains the scores under the 11-point system, 
    and the second list contains the scores under the 21-point system.
    
    Example:
    >>> calculate_table_tennis_scores("WWLLWE")
    (["2:2"], ["2:2"])
    >>> calculate_table_tennis_scores("WWWWWWWWWWWWLWE")
    (["11:0", "1:1"], ["12:1"])
    """
    
    def parse_scores(record: str, win_point: int) -> List[str]:
        player_score = 0
        opponent_score = 0
        
        for char in record:
            if char == 'W':
                player_score += 1
            elif char == 'L':
                opponent_score += 1
            
            # Check if game ends under this system
            if player_score >= win_point or opponent_score >= win_point:
                # Game ends when someone reaches the win point
                break
        
        return [f"{player_score}:{opponent_score}"]
    
    # Parse for both systems
    result = []
    
    # 11-point system
    scores_11 = parse_scores(record, 11)
    result.append(scores_11)
    
    # 21-point system
    scores_21 = parse_scores(record, 21)
    result.append(scores_21)
    
    return result

# Note: The function returns a list of two lists as specified in the type hint
# However, based on the docstring examples showing tuples, we might need to adjust