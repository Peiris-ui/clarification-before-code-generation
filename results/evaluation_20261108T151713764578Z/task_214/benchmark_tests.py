def check(candidate):
    assert candidate([(3, 10)]) == 7
    assert candidate([(3, 8), (5, 8)]) == 1
    assert candidate([(1, 2), (2, 3), (3, 4)]) == 1
    assert candidate([(2, 4), (3, 6)]) == 2
    assert candidate([(1, 3), (2, 5), (4, 1)]) == 0

def test_check():
    check(minimum_taste_difference)

test_check()
