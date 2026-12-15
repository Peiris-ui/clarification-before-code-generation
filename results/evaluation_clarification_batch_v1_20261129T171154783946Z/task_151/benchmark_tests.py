def check(candidate):
    test_cases = [
        (4, [3, -2, 0, 1, -5], "3x^4-2x^3+x-5"),
        (2, [0, 4, -1], "4x-1"),
        (0, [7], "7"),
        (3, [1, -1, 0, 1], "x^3-x^2+1"),
    ]

    for i, (n, coeffs, expected) in enumerate(test_cases):
        result = candidate(n, coeffs)
        assert result == expected, f"Test case {i + 1} failed: expected {expected}, got {result}"

def test_check():
    check(polynomial_to_string)

test_check()
