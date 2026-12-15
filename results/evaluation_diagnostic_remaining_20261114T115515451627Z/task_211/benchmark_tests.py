def check(candidate):
    assert candidate([3, 7, 5]) == 1 or candidate([3, 7, 5]) == 9
    assert candidate([20, 14, 8]) == 26 or candidate([20, 14, 8]) == 2
    assert candidate([12, 6, 18]) == 0 or candidate([12, 6, 18]) == 24
    assert candidate([-4, 0, -8]) == -12 or candidate([-4, 0, -8]) == 4
    assert candidate([15, 5, 10]) == 0 or candidate([15, 5, 10]) == 20

def test_check():
    check(find_missing_number)

test_check()
