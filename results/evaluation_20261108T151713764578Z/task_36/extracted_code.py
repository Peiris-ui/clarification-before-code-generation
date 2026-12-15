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
    
    def parse_games(record: str, max_points: int) -> List[str]:
        games = []
        player_score = 0
        opponent_score = 0
        
        for char in record:
            if char == 'W':
                player_score += 1
            elif char == 'L':
                opponent_score += 1
            
            # Check if game ends (reaches max_points)
            if player_score >= max_points or opponent_score >= max_points:
                games.append(f"{player_score}:{opponent_score}")
                player_score = 0
                opponent_score = 0
        
        return games
    
    # Parse for both scoring systems
    eleven_scores = parse_games(record, 11)
    twenty_one_scores = parse_games(record, 21)
    
    return [eleven_scores, twenty_one_scores]