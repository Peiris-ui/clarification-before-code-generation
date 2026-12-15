from typing import List, Tuple

def minimum_taste_difference(ingredients: List[Tuple[int, int]]) -> int:
    """
    Calculates the minimum absolute difference between the total sourness and total bitterness of a combination of ingredients. The total sourness is the product of the sourness of each ingredient used, and the total bitterness is the sum of the bitterness of each ingredient used. At least one ingredient must be used.

    Parameters:
    ingredients: A list of tuples, where each tuple contains the sourness and bitterness of an ingredient.

    Returns:
    The minimum absolute difference between total sourness and total bitterness.
    """
    n = len(ingredients)
    min_diff = float('inf')
    
    def backtrack(index: int, sourness: int, bitterness: int, count: int):
        nonlocal min_diff
        
        if index == n:
            if count > 0:
                diff = abs(sourness - bitterness)
                min_diff = min(min_diff, diff)
            return
        
        # Option 1: Include current ingredient
        backtrack(index + 1, sourness * ingredients[index][0], 
                  bitterness + ingredients[index][1], count + 1)
        
        # Option 2: Skip current ingredient
        backtrack(index + 1, sourness, bitterness, count)
    
    backtrack(0, 1, 0, 0)
    return min_diff