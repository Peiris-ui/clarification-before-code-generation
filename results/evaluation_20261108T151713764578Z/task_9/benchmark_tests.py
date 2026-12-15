def check(candidate):
    assert candidate(1, 1) == 1
    assert candidate(2, 2) == 2
    assert candidate(3, 3) == 6
    assert candidate(4, 2) == 2
    assert candidate(1000, 10) == 566585
    assert candidate(2, 3) == 6
    assert candidate(1000, 1000) == 67911
    assert candidate(999, 66) == 501817
    assert candidate(5, 3) == 30

def test_check():
    check(count_coloring_methods)

test_check()
