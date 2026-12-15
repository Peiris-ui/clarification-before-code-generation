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
            elif char == 'E':
                # Determine the winner based on who has more points
                if player_score > opponent_score:
                    winner = "1"
                else:
                    winner = "0"
                
                # Cap scores at max_points for display
                display_player = min(player_score, max_points)
                display_opponent = min(opponent_score, max_points)
                
                games.append(f"{display_player}:{display_opponent}")
                
                # Reset for next game
                player_score = 0
                opponent_score = 0
        
        return games
    
    # Parse for both 11-point and 21-point systems
    eleven_point_scores = parse_games(record, 11)
    twenty_one_point_scores = parse_games(record, 21)
    
    return [eleven_point_scores, twenty_one_point_scores]