def check(candidate):
    assert candidate(3, "1 3 2") == [1, 2, 3], "Test 1 failed"
    assert candidate(3, "1 2 3") == "ERROR", "Test 2 failed"
    assert candidate(4, "2 1 4 3") == [2, 1, 3, 4], "Test 3 failed"
    assert candidate(5, "5 4 3 2 1") == [5, 4, 3, 1, 2], "Test 4 failed"
    assert candidate(4, "1 4 3 2") == [1, 4, 2, 3], "Test 5 failed"

def test_check():
    check(previous_permutation)

test_check()
