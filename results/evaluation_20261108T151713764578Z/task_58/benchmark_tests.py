def check(candidate):
    assert candidate(10) == [(4, 2, 2), (6, 3, 3), (8, 3, 5), (10, 3, 7)]
    assert candidate(12) == [(4, 2, 2), (6, 3, 3), (8, 3, 5), (10, 3, 7), (12, 5, 7)]
    assert candidate(0) == []
    assert candidate(2) == []
    assert candidate(4) == [(4, 2, 2)]

def test_check():
    check(goldbach_conjecture)

test_check()
