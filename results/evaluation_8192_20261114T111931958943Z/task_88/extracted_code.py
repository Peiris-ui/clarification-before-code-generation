def count_matches(items: list[list[str]], rule_key: str, rule_value: str) -> int:
    """
    Counts the number of items that match the given search rule.

    >>> count_matches([["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]], "color", "silver")
    1
    >>> count_matches([["phone","blue","pixel"],["computer","silver","phone"],["phone","gold","iphone"]], "type", "phone")
    2
    >>> count_matches([["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]], "name", "iphone")
    1
    >>> count_matches([["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]], "color", "blue")
    1
    >>> count_matches([["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]], "name", "lenovo")
    1
    """
    mapping = {
        "type": 0,
        "color": 1,
        "name": 2
    }

    count = 0
    for item in items:
        if rule_key in mapping:
            index = mapping[rule_key]
            if item[index] == rule_value:
                count += 1
    
    return count