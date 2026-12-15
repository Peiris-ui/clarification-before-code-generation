def check(candidate):
    test_cases = [
        ([[1,2,3], [4,5,6], [7,8,9]], 25),
        ([[1,1], [1,1]], 4),
        ([[5]], 5),
        ([[1,2], [3,4]], 10),
        ([[2,0,0], [0,1,0], [0,0,3]], 6)
    ]
    for mat, expected in test_cases:
        result = candidate(mat)
        assert result == expected, f"Input: {mat}, Expected: {expected}, Got: {result}"

def test_check():
    check(diagonal_sum)

test_check()
