def check(candidate):
    assert candidate(10, 2, [(5, 10), (4, 7)]) == 17
    assert candidate(10, 3, [(3, 6), (4, 7), (2, 4)]) == 17
    assert candidate(15, 4, [(3, 8), (5, 15), (6, 10), (7, 6)]) == 33
    assert candidate(5, 2, [(2, 3), (3, 4)]) == 7
    assert candidate(7, 3, [(1, 2), (2, 5), (3, 7)]) == 14

def test_check():
    check(max_herb_value)

test_check()
