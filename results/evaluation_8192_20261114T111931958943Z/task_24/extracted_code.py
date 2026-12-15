def num_tile_possibilities(tiles: str) -> int:
    """Given a set of letter tiles, each represented by a letter in `tiles`, return the number of possible non-empty letter sequences that can be printed.

    Args:
        tiles: A string representing the set of letter tiles.

    Returns:
        The number of possible letter sequences.
    """
    from collections import Counter
    
    def backtrack(used, current):
        count = 0
        for tile in tiles:
            if not used[tile]:
                used[tile] = True
                count += 1 + backtrack(used, current + tile)
                used[tile] = False
        return count
    
    used = Counter()
    return backtrack(used, "")