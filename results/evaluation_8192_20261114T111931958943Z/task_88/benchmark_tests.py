def check(candidate):
    test_cases = [
        (
            [["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]],
            "color", "silver", 1
        ),
        (
            [["phone","blue","pixel"],["computer","silver","phone"],["phone","gold","iphone"]],
            "type", "phone", 2
        ),
        (
            [["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]],
            "name", "iphone", 1
        ),
        (
            [["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]],
            "color", "blue", 1
        ),
        (
            [["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]],
            "name", "lenovo", 1
        ),
    ]
    for items, rule_key, rule_value, expected in test_cases:
        result = candidate(items, rule_key, rule_value)
        assert result == expected, f"Input: items={items}, rule_key={rule_key}, rule_value={rule_value}, Expected: {expected}, Got: {result}"

def test_check():
    check(count_matches)

test_check()
