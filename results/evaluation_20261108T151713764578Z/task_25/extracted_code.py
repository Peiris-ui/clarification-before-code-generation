def longest_substring_length(s: str, k: int) -> int:
    """
    Given a string s and an integer k, find the length of the longest substring that contains at most k distinct characters.

    :param s: A string.
    :param k: The maximum number of distinct characters allowed in the substring.
    :return: The length of the longest substring.

    Example 1:
    >>> longest_substring_length("eceba", 2)
    3
    # Explanation: The longest substring with at most 2 distinct characters is "ece" with a length of 3.

    Example 2:
    >>> longest_substring_length("aa", 1)
    2
    # Explanation: The longest substring with at most 1 distinct character is "aa" with a length of 2.
    """
    if not s or k == 0:
        return 0

    char_count = {}
    left = 0
    max_len = 0

    for right in range(len(s)):
        char = s[right]
        char_count[char] = char_count.get(char, 0) + 1

        while len(char_count) > k:
            left_char = s[left]
            char_count[left_char] -= 1
            if char_count[left_char] == 0:
                del char_count[left_char]
            left += 1

        max_len = max(max_len, right - left + 1)

    return max_len