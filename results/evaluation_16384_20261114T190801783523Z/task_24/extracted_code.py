def num_tile_possibilities(tiles: str) -> int:
    """Given a set of letter tiles, each represented by a letter in `tiles`, return the number of possible non-empty letter sequences that can be printed.

    Args:
        tiles: A string representing the set of letter tiles.

    Returns:
        The number of possible letter sequences.

    Examples:
        >>> num_tile_possibilities("AAB")
        8
        >>> num_tile_possibilities("AAABBC")
        188
        >>> num_tile_possibilities("V")
        1
    """
    tiles = sorted(list(tiles))
    n = len(tiles)
    count = 0

    def backtrack(used):
        nonlocal count
        for i in range(n):
            if not used[i]:
                used[i] = True
                count += 1
                backtrack(used)
                used[i] = False

    backtrack([False] * n)
    return count