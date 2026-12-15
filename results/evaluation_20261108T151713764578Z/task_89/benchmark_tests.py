def check(candidate):
    test_cases = [
        ((3, 3, 1, (1, 1), (3, 3), {(2, 2)}), 2),
        ((4, 4, 2, (1, 1), (4, 4), {(2, 2), (3, 3)}), 4),
        ((2, 3, 0, (1, 1), (2, 3), set()), 4)
    ]
    for params, expected in test_cases:
        result = candidate(*params)
        assert result == expected, f"Input: {params}, Expected: {expected}, Got: {result}"

def test_check():
    check(count_maze_paths)

test_check()
