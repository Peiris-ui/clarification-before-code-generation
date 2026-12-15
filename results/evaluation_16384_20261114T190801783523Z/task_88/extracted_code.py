def count_matches(items: list[list[str]], rule_key: str, rule_value: str) -> int:
    mapping = {
        "type": 0,
        "color": 1,
        "name": 2
    }
    index = mapping[rule_key]
    count = 0
    for item in items:
        if item[index] == rule_value:
            count += 1
    return count