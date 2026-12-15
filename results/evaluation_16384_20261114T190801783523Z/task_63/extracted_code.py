def remove_duplicates_list(lst: list) -> list:
    """Remove all duplicate elements from a list.
    >>> remove_duplicates_list([1, 2, 3, 2, 4, 5, 1])
    [1, 2, 3, 4, 5]
    >>> remove_duplicates_list(["apple", "banana", "apple", "cherry"])
    ['apple', 'banana', 'cherry']
    """
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result