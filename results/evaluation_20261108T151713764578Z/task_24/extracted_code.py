def num_tile_possibilities(tiles: str) -> int:
    """Given a set of letter tiles, each represented by a letter in `tiles`, return the number of possible non-empty letter sequences that can be printed.

    Args:
        tiles: A string representing the set of letter tiles.

    Returns:
        The number of possible letter sequences.
    """
    from collections import Counter
    
    def backtrack(used, current):
        if not used:
            return 0
        
        count = 0
        for i in range(len(tiles)):
            if not used[i]:
                used[i] = True
                count += 1 + backtrack(used, current + tiles[i])
                used[i] = False
        
        return count
    
    return backtrack([False] * len(tiles), "")