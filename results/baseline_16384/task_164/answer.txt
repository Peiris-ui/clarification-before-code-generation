def calculate_string_distance(string1: str, string2: str) -> int:
    """
    This function, calculate_string_distance, computes the "distance" between two strings. The distance is defined as the minimum number of single-character edits (insertions, deletions, or substitutions) required to change one string into the other. 
    This kind of measurement is often known as Levenshtein distance.

    Examples:
    >>> calculate_string_distance("abcdefg", "abcdef")
    1
    >>> calculate_string_distance("ab", "ab")
    0
    >>> calculate_string_distance("mnklj", "jlknm")
    4
    """
    m = len(string1)
    n = len(string2)

    # Create a matrix to store distances
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    # Compute distances
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if string1[i - 1] == string2[j - 1]:
                cost = 0
            else:
                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,      # Deletion
                dp[i][j - 1] + 1,      # Insertion
                dp[i - 1][j - 1] + cost # Substitution
            )

    return dp[m][n]